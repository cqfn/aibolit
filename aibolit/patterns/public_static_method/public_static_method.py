# SPDX-FileCopyrightText: Copyright (c) 2019-2026 Aibolit
# SPDX-License-Identifier: MIT
from typing import List

from aibolit.ast_framework import ASTNodeType, AST
from aibolit.ast_framework.ast_node import ASTNode


class PublicStaticMethod:
    """
    Check method with 'public static'
    """
    _type_declarations = frozenset({
        ASTNodeType.INTERFACE_DECLARATION,
        ASTNodeType.CLASS_DECLARATION,
        ASTNodeType.ENUM_DECLARATION,
        ASTNodeType.ANNOTATION_DECLARATION,
    })

    def _is_in_interface(self, node: ASTNode) -> bool:
        parent = node.parent
        while parent is not None:
            if parent.node_type in self._type_declarations:
                return parent.node_type == ASTNodeType.INTERFACE_DECLARATION
            parent = parent.parent
        return False

    def _check_public_static(self, node: ASTNode):
        if 'static' not in node.modifiers:
            return False
        if 'public' in node.modifiers:
            return True
        # Interface methods are implicitly public unless explicitly
        # private (JLS 9.4), so an omitted modifier still means public.
        if 'private' in node.modifiers or 'protected' in node.modifiers:
            return False
        return self._is_in_interface(node)

    def value(self, ast: AST):
        lines: List[int] = []
        for method_declaration in ast.proxy_nodes(ASTNodeType.METHOD_DECLARATION):
            if self._check_public_static(method_declaration):
                lines.append(method_declaration.line)
        return lines
