import unittest
from roforge.analyzers import analyze_code, analyze_performance, dependencies


class CoreTests(unittest.TestCase):
    def test_code(self):
        source = ("-- != && game.GetService()\n"
                  'local text = "!= ||"\n'
                  "if a != b && ready then\n"
                  'local players = game.GetService("Players")\n'
                  "end\n--[=[\n!= ||\n]=]\n")
        self.assertEqual([(w.line, w.code) for w in analyze_code(source)],
                         [(3, "C001"), (3, "C002"), (4, "C003")])
        self.assertEqual(analyze_code('local p = game:GetService("Players")'), [])

    def test_performance(self):
        source = ("while true do\n"
                  "  workspace:GetDescendants()\n"
                  "  wait(1)\nend\n"
                  "task.wait(1) -- wait(1)\n")
        self.assertEqual([(w.line, w.code) for w in analyze_performance(source)],
                         [(1, "P001"), (2, "P003"), (3, "P002")])
        self.assertEqual(analyze_performance("task.spawn(work)"), [])

    def test_dependencies(self):
        source = ('-- require("ignored")\n'
                  'local a = require(script.Parent.Config)\n'
                  'local b = require("Shared/Other")\n'
                  'local c = require(12345)\n'
                  'local d = require(getModule())\n'
                  'local s = \"require(fake)\"\n'
                  'object.require(fake)\n')
        self.assertEqual([(d.line, d.target) for d in dependencies(source)],
                         [(2, "script.Parent.Config"), (3, '"Shared/Other"'), (4, "12345")])
        self.assertEqual(dependencies("print('hello')"), [])


if __name__ == "__main__":
    unittest.main()
