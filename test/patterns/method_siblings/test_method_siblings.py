# SPDX-FileCopyrightText: Copyright (c) 2019-2026 Aibolit
# SPDX-License-Identifier: MIT

from pathlib import Path
import unittest

from aibolit.patterns.method_siblings.method_siblings import MethodSiblings
from aibolit.ast_framework import AST
from aibolit.utils.ast_builder import build_ast


class MethodSiblingsTestCase(unittest.TestCase):
    current_directory = Path(__file__).absolute().parent

    def test_find_simple_method_siblings(self):
        filepath = self.current_directory / 'SimpleMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [5, 8])

    def test_find_alternate_method_siblings(self):
        filepath = self.current_directory / 'AlternateMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [5, 11])

    def test_find_siblings_after_unrelated_method(self):
        filepath = self.current_directory / 'UnrelatedFirstMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [8, 11])

    def test_ignore_uppercase_first_method(self):
        filepath = self.current_directory / 'UppercaseFirstMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [8, 11])

    def test_find_uppercase_siblings(self):
        filepath = self.current_directory / 'UppercaseMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [8, 11])

    def test_ignore_partial_first_segment(self):
        filepath = self.current_directory / 'PrefixOnlyMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [])

    def test_ignore_single_word_second_method(self):
        filepath = self.current_directory / 'SingleWordLastMethodSiblings.java'
        ast = AST.build_from_javalang(build_ast(filepath))
        pattern = MethodSiblings()
        lines = pattern.value(ast)
        self.assertEqual(lines, [])
