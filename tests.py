# sticky_notes/tests.py
from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):
    def setUp(self):
        # Create a Note object for testing
        Note.objects.create(title="Test Note", content="This is a test note.")

    def test_note_has_title(self):
        note = Note.objects.get(id=1)
        self.assertEqual(note.title, "Test Note")

    def test_note_has_content(self):
        note = Note.objects.get(id=1)
        self.assertEqual(note.content, "This is a test note.")


class NoteViewTest(TestCase):
    def setUp(self):
        # Create a Note object for testing views
        self.note = Note.objects.create(title="View Test", content="Testing views")

    def test_note_list_view(self):
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "View Test")

    def test_note_detail_view(self):
        response = self.client.get(reverse("note_detail", args=[self.note.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Testing views")

    def test_create_note_view(self):
        response = self.client.post(reverse("note_create"), {
            "title": "New Note",
            "content": "Created in test"
        })
        # Should redirect after successful create
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.last().title, "New Note")

    def test_update_note_view(self):
        response = self.client.post(reverse("note_update", args=[self.note.id]), {
            "title": "Updated Title",
            "content": "Updated Content"
        })
        self.assertEqual(response.status_code, 302)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Title")

    def test_delete_note_view(self):
        response = self.client.post(reverse("note_delete", args=[self.note.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(id=self.note.id).exists())
