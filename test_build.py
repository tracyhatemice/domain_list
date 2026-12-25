import unittest

from build import analyse_data, lite_domains


class LiteDomainsTest(unittest.TestCase):
    def test_only_existing_whole_label_ancestors_cover_descendants(self):
        domains = {
            "com", "example.com", "a.b.example.com", "notexample.com",
            "sub.example.org", "sub.sub.example.org", "other.example.org",
            "api.example.co.uk",
        }
        self.assertEqual(
            lite_domains(domains),
            sorted(domains - {"a.b.example.com", "sub.sub.example.org"}),
        )

    def test_resolve_rules_before_compacting_each_list(self):
        full_cn, full_gfw, lite_cn, lite_gfw = analyse_data(
            "example.com\napi.example.com\ncdn.local.org",
            "server=/trusted.local.org/114.114.114.114",
            "",
            "proxy.example.com\nchild.remote.net\napi.other.net",
            "(***)unused.org\n(!**)unused.net\n(!%!)example.com\n(@&@)remote.net",
        )
        self.assertEqual(lite_cn, ["api.example.com", "cdn.local.org", "trusted.local.org"])
        self.assertEqual(lite_gfw, ["api.other.net", "proxy.example.com", "remote.net"])
        self.assertEqual(full_cn, ["api.example.com", "cdn.local.org", "trusted.local.org"])
        self.assertEqual(full_gfw, ["api.other.net", "child.remote.net", "proxy.example.com", "remote.net"])
