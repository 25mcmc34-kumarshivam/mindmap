"""CLI validation tests that require no Node or browser installation."""
import unittest

from markmap_to_pdf import MarkmapError, build_parser, validate


class NumericValidationTests(unittest.TestCase):
    def test_defaults_are_valid(self):
        validate(build_parser().parse_args(["sample.md"]))

    def test_nonfinite_values_are_rejected(self):
        for option in ("scale", "zoom", "padding",
                       "spacing-vertical", "spacing-horizontal", "timeout"):
            for value in ("nan", "inf", "-inf"):
                with self.subTest(option=option, value=value):
                    args = build_parser().parse_args(
                        ["sample.md", f"--{option}={value}"])
                    with self.assertRaisesRegex(MarkmapError, "must be finite"):
                        validate(args)



class BoundaryValidationTests(unittest.TestCase):
    def test_documented_numeric_limits_are_accepted(self):
        for option, values in {
            'scale': ('0.1', '16'), 'zoom': ('0.1', '200'),
            'padding': ('0',), 'max-width': ('0',),
            'spacing-vertical': ('0',), 'spacing-horizontal': ('0',),
            'timeout': ('0.001',),
        }.items():
            for value in values:
                with self.subTest(option=option, value=value):
                    validate(build_parser().parse_args(['sample.md', f'--{option}={value}']))

    def test_invalid_ranges_produce_actionable_option_errors(self):
        for option, values in {
            'scale': ('0', '0.099', '16.001'),
            'zoom': ('0', '0.099', '200.001'),
            'padding': ('-1',), 'max-width': ('-1',),
            'spacing-vertical': ('-1',), 'spacing-horizontal': ('-1',),
            'timeout': ('0', '-1'),
        }.items():
            for value in values:
                with self.subTest(option=option, value=value):
                    args = build_parser().parse_args(['sample.md', f'--{option}={value}'])
                    with self.assertRaisesRegex(MarkmapError, '--' + option):
                        validate(args)


if __name__ == '__main__':
    unittest.main()
