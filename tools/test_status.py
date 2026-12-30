"""Steam 공지에서 패치 내역을 골라내는 규칙을 확인한다."""
import unittest

from status import is_update


class UpdateTests(unittest.TestCase):
    def test_untagged_official_updates(self):
        for title in ('V1.360 Patch Notes', 'Changelog V1.350', 'Update Log V1.340'):
            with self.subTest(title=title):
                self.assertTrue(is_update({
                    'feedname': 'steam_community_announcements',
                    'title': title,
                }))

    def test_tagged_patch_without_version(self):
        self.assertTrue(is_update({'tags': ['patchnotes'], 'title': 'Hotfix'}))

    def test_unrelated_announcements(self):
        for title in ('Update Plan & New Version Adjustments', 'V1.360 Bundle Sale'):
            with self.subTest(title=title):
                self.assertFalse(is_update({
                    'feedname': 'steam_community_announcements',
                    'title': title,
                }))

    def test_unofficial_article(self):
        self.assertFalse(is_update({'feedname': 'press', 'title': 'V1.360 Patch Notes'}))


if __name__ == '__main__':
    unittest.main()
