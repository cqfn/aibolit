# SPDX-FileCopyrightText: Copyright (c) 2019-2026 Aibolit
# SPDX-License-Identifier: MIT
import os

from aibolit.ast_framework.ast import AST
from aibolit.ast_framework.ast_node import ASTNode
from aibolit.ast_framework.ast_node_type import ASTNodeType
from aibolit.types_decl import LineNumber
from aibolit.utils.ast_builder import build_ast


class MutableIndex:
    def __init__(self):
        pass

    def value(self, filename: str | os.PathLike) -> list[LineNumber]:
        """
        Traverse over AST tree and finds loops with mutable index

        :return: List of line number of loops with mutable index
        """
        result = set()
        ast = AST.build_from_javalang(build_ast(filename))
        for node in ast.proxy_nodes(ASTNodeType.FOR_STATEMENT):
            names, fields = self._collect_index_names(ast, node)
            for_body = ast.subtree(node.body)
            result.update(self._handle_assignment(names, fields, for_body))
            result.update(self._handle_unary_operations(names, fields, for_body))
        return sorted(result)

    def _collect_index_names(self, ast: AST, node: ASTNode) -> tuple[set[str], set[str]]:
        """
        Collect names of loop indexes from the loop control.

        :return: names reachable as bare references, and names of the
            fields among them, which are also reachable through "this"
        """
        declared = set()
        assigned = set()
        node_control = ast.subtree(node.control)
        for decl in node_control.proxy_nodes(ASTNodeType.VARIABLE_DECLARATOR):
            declared.add(decl.name)
        for assignment in node_control.proxy_nodes(ASTNodeType.ASSIGNMENT):
            target = assignment.expressionl
            if target.node_type == ASTNodeType.MEMBER_REFERENCE:
                assigned.add(target.member)
            elif (member := self._this_member(target)) is not None:
                assigned.add(member)
        return declared | assigned, assigned - declared

    def _handle_assignment(
        self, names: set[str], fields: set[str], for_body: AST,
    ) -> set[LineNumber]:
        result = set()
        for op in for_body.proxy_nodes(ASTNodeType.ASSIGNMENT):
            expr = op.expressionl
            if self._is_index(expr, names, fields):
                result.add(expr.line)
        return result

    def _handle_unary_operations(
        self, names: set[str], fields: set[str], for_body: AST,
    ) -> set[LineNumber]:
        result = set()
        unary_operators = ('++', '--')
        for op in for_body.proxy_nodes(ASTNodeType.STATEMENT_EXPRESSION):
            expr = op.expression
            if self._is_index(expr, names, fields):
                operators = (expr.prefix_operators or []) + (expr.postfix_operators or [])
                if any(operator in unary_operators for operator in operators):
                    result.add(expr.line)
        return result

    def _is_index(self, expr: ASTNode, names: set[str], fields: set[str]) -> bool:
        if expr.node_type == ASTNodeType.MEMBER_REFERENCE:
            return expr.member in names
        return self._this_member(expr) in fields

    def _this_member(self, expr: ASTNode) -> str | None:
        if expr.node_type != ASTNodeType.THIS:
            return None
        selectors = expr.selectors or []
        if len(selectors) != 1 or selectors[0].node_type != ASTNodeType.MEMBER_REFERENCE:
            return None
        return selectors[0].member
