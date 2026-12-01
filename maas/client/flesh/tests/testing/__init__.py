"""Test helpers for `maas.client.flesh`."""

__all__ = ["capture_parse_error"]

import argparse

from .... import flesh
from ....testing import TestCase
from ....utils.tests.test_profiles import make_profile


def capture_parse_error(parser, *args):
    """Capture `argparse.ArgumentError` using the public parsing API."""
    parser.exit_on_error = False
    try:
        parser.parse_args(args)
    except argparse.ArgumentError as error:
        return error
    else:
        return None


class TestCaseWithProfile(TestCase):
    """Base test case class for all of `flesh` commands.

    This creates an empty default profile.
    """

    def setUp(self):
        self.profile = make_profile("default")
        self.patch(flesh, "PROFILE_NAMES", ["default"])
        self.patch(flesh, "PROFILE_DEFAULT", self.profile)
        super(TestCaseWithProfile, self).setUp()
