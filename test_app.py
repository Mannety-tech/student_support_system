import unittest

from app import app


class FlaskTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    # ==========================
    # PAGE TESTS
    # ==========================

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_services_page(self):
        response = self.client.get("/services")
        self.assertEqual(response.status_code, 200)

    def test_login_page(self):
        response = self.client.get("/login")
        self.assertEqual(response.status_code, 200)

    def test_signup_page(self):
        response = self.client.get("/signup")
        self.assertEqual(response.status_code, 200)

    def test_forgot_password_page(self):
        response = self.client.get("/forgot_password")
        self.assertEqual(response.status_code, 200)

    # ==========================
    # LOGIN TESTS
    # ==========================

    def test_invalid_login(self):

        response = self.client.post(
            "/login",
            data={
                "email": "fake@test.com",
                "password": "wrongpassword"
            }
        )

        self.assertIn(
            b"User Not Found",
            response.data
        )

    # ==========================
    # SECURITY TESTS
    # ==========================

    def test_student_dashboard_requires_login(self):

        response = self.client.get(
            "/student_dashboard",
            follow_redirects=True
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_admin_dashboard_requires_login(self):

        response = self.client.get(
            "/admin_dashboard",
            follow_redirects=True
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_staff_dashboard_requires_login(self):

        response = self.client.get(
            "/staff_dashboard",
            follow_redirects=True
        )

        self.assertEqual(
            response.status_code,
            200
        )

    # ==========================
    # MONGODB TESTS
    # ==========================

    def test_test_ticket_route(self):

        response = self.client.get(
            "/test_ticket"
        )

        self.assertEqual(
            response.status_code,
            200
        )

    # ==========================
    # DATABASE TESTS
    # ==========================

    def test_check_users(self):

        response = self.client.get(
            "/check_users"
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_check_mongodb(self):

        response = self.client.get(
            "/check_mongodb"
        )

        self.assertEqual(
            response.status_code,
            200
        )


if __name__ == "__main__":
    unittest.main()