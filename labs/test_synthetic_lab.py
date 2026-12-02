"""New synthetic lab: deny-by-default object and function authorization."""
import unittest


def allowed(actor, role, owner, operation):
    if not actor or not owner or role not in {"member", "admin"}:
        return False
    if operation == "delete":
        return role == "admin"
    return operation == "read" and (actor == owner or role == "admin")

class AuthorizationTests(unittest.TestCase):
    def test_owner_read(self):
        self.assertTrue(allowed("alice", "member", "alice", "read"))
    def test_cross_owner_denied(self):
        self.assertFalse(allowed("bob", "member", "alice", "read"))
    def test_member_admin_function_denied(self):
        self.assertFalse(allowed("alice", "member", "alice", "delete"))
    def test_admin_delete(self):
        self.assertTrue(allowed("admin", "admin", "alice", "delete"))
    def test_unknown_role_and_operation(self):
        self.assertFalse(allowed("alice", "unknown", "alice", "read"))
        self.assertFalse(allowed("alice", "admin", "alice", "unknown"))

if __name__ == "__main__":
    unittest.main()
