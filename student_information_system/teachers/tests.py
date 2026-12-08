from django.test import TestCase


class PublicTeacherViewsTests(TestCase):
    def test_teacher_list_is_public(self):
        response = self.client.get("/teachers/")
        self.assertEqual(response.status_code, 200)

    def test_teacher_create_is_public(self):
        response = self.client.get("/teachers/create/")
        self.assertEqual(response.status_code, 200)
