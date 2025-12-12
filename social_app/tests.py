"""
Tests for social media app.
"""
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post, Comment, Like, UserProfile


class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(author=self.user, content='Test post content')

    def test_post_creation(self):
        self.assertEqual(self.post.author, self.user)
        self.assertEqual(self.post.content, 'Test post content')
        self.assertIsNotNone(self.post.created_at)

    def test_post_str(self):
        expected = f"{self.user.username} - Test post content"
        self.assertEqual(str(self.post), expected)

    def test_like_count(self):
        self.assertEqual(self.post.like_count, 0)
        Like.objects.create(post=self.post, user=self.user)
        self.assertEqual(self.post.like_count, 1)

    def test_comment_count(self):
        self.assertEqual(self.post.comment_count, 0)
        Comment.objects.create(post=self.post, author=self.user, content='Test comment')
        self.assertEqual(self.post.comment_count, 1)


class CommentModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(author=self.user, content='Test post')
        self.comment = Comment.objects.create(
            post=self.post, author=self.user, content='Test comment'
        )

    def test_comment_creation(self):
        self.assertEqual(self.comment.post, self.post)
        self.assertEqual(self.comment.author, self.user)
        self.assertEqual(self.comment.content, 'Test comment')


class LikeModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(author=self.user, content='Test post')

    def test_like_creation(self):
        like = Like.objects.create(post=self.post, user=self.user)
        self.assertEqual(like.post, self.post)
        self.assertEqual(like.user, self.user)

    def test_unique_like_constraint(self):
        Like.objects.create(post=self.post, user=self.user)
        with self.assertRaises(Exception):
            Like.objects.create(post=self.post, user=self.user)


class UserProfileModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.profile = UserProfile.objects.create(
            user=self.user, bio='Test bio', location='Test location'
        )

    def test_profile_creation(self):
        self.assertEqual(self.profile.user, self.user)
        self.assertEqual(self.profile.bio, 'Test bio')
        self.assertEqual(self.profile.location, 'Test location')

    def test_post_count(self):
        self.assertEqual(self.profile.post_count, 0)
        Post.objects.create(author=self.user, content='Test post')
        self.assertEqual(self.profile.post_count, 1)
