#!/usr/bin/env python3
"""Tests for bundled-plugin detection in hash-repo manifest tooling."""

import json
import os
import tempfile
import unittest

from build_manifest import (
    load_bundled_plugin_index,
    release_is_bundled,
)


class BundledPluginIndexTests(unittest.TestCase):
    def test_load_bundled_plugin_index_reads_plugin_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            core_dir = os.path.join(tmp, 'core')
            os.makedirs(core_dir)
            payload = {
                'plugins/generic/tinymce/index.php': 'abc',
                'plugins/reports/articles/ArticleReportPlugin.php': 'def',
                'lib/pkp/includes/bootstrap.php': 'ghi',
            }
            with open(os.path.join(core_dir, 'ojs-3.5.0.7.json'), 'w', encoding='utf-8') as handle:
                json.dump(payload, handle)
            index = load_bundled_plugin_index(core_dir, 'ojs')
            self.assertEqual(index, {('generic', 'tinymce'), ('reports', 'articles')})

    def test_release_is_bundled_matches_gallery_category(self):
        index = {('generic', 'credit')}
        row = {
            'product': 'credit',
            'gallery_category': 'generic',
            'categories': ['generic'],
        }
        self.assertTrue(release_is_bundled(row, index))

    def test_release_is_bundled_ignores_gallery_only_plugins(self):
        index = {('generic', 'tinymce')}
        row = {
            'product': 'crossrefReferenceLinking',
            'gallery_category': 'generic',
            'categories': ['generic'],
        }
        self.assertFalse(release_is_bundled(row, index))

    def test_release_is_bundled_checks_resolved_categories(self):
        index = {('generic', 'datacite')}
        row = {
            'product': 'datacite',
            'gallery_category': 'importexport',
            'categories': ['importexport', 'generic'],
        }
        self.assertTrue(release_is_bundled(row, index))


if __name__ == '__main__':
    unittest.main()

