"""Offline lab: BOLA (object level) versus BFLA (function level).

Educational example written with AI assistance. Everything runs in memory.
"""
import unittest

ORDERS = {
    1: {"owner": "alice", "total": 40},
    2: {"owner": "bob", "total": 99},
}
USERS = {"alice": "user", "bob": "user", "root": "admin"}


def get_order_vulnerable(user, order_id):
    """Checks that the caller is logged in, but not that the order is theirs."""
    if user not in USERS:
        return 401, None
    order = ORDERS.get(order_id)
    return (200, order) if order else (404, None)


def get_order_fixed(user, order_id):
    if user not in USERS:
        return 401, None
    order = ORDERS.get(order_id)
    if order is None or (order["owner"] != user and USERS[user] != "admin"):
        # Same answer for "missing" and "not yours", so ids cannot be probed.
        return 404, None
    return 200, order


def delete_order_vulnerable(user, order_id):
    """The function is exposed to every logged-in user."""
    return (200, None) if user in USERS else (401, None)


def delete_order_fixed(user, order_id):
    if user not in USERS:
        return 401, None
    if USERS[user] != "admin":
        return 403, None
    return 200, None


class BolaTests(unittest.TestCase):
    def test_vulnerable_handler_leaks_other_users_order(self):
        status, body = get_order_vulnerable("alice", 2)
        self.assertEqual(status, 200)
        self.assertEqual(body["owner"], "bob")

    def test_fixed_handler_blocks_other_users_order(self):
        self.assertEqual(get_order_fixed("alice", 2), (404, None))

    def test_fixed_handler_allows_owner_and_admin(self):
        self.assertEqual(get_order_fixed("alice", 1)[0], 200)
        self.assertEqual(get_order_fixed("root", 1)[0], 200)

    def test_missing_and_foreign_ids_look_the_same(self):
        self.assertEqual(get_order_fixed("alice", 2), get_order_fixed("alice", 999))

    def test_anonymous_is_rejected(self):
        self.assertEqual(get_order_fixed("nobody", 1), (401, None))


class BflaTests(unittest.TestCase):
    def test_vulnerable_delete_is_open_to_normal_users(self):
        self.assertEqual(delete_order_vulnerable("alice", 1)[0], 200)

    def test_fixed_delete_needs_admin(self):
        self.assertEqual(delete_order_fixed("alice", 1)[0], 403)
        self.assertEqual(delete_order_fixed("root", 1)[0], 200)


if __name__ == "__main__":
    unittest.main()
