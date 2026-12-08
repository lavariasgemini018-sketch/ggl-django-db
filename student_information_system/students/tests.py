from django.test import TestCase


class PublicStudentViewsTests(TestCase):
    def test_student_list_is_public(self):
        response = self.client.get("/students/list/")
        self.assertEqual(response.status_code, 200)

    def test_student_create_is_public(self):
        response = self.client.get("/students/create/")
        self.assertEqual(response.status_code, 200)
