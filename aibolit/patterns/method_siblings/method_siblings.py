# SPDX-FileCopyrightText: Copyright (c) 2019-2026 Aibolit
# SPDX-License-Identifier: MIT
import re
from collections import defaultdict
from typing import Dict, List, Set

from aibolit.ast_framework import ASTNodeType, AST


class MethodSiblings:
    """
    Count those methods, which
    start with the same names
    """
    @staticmethod
    def _name_parts(name: str) -> List[str]:
        return [part for part in re.split('([A-Z][^A-Z]*)', name) if part]

    def value(self, ast: AST) -> List[int]:
        groups: Dict[str, Set[int]] = defaultdict(set)
        for node in ast.proxy_nodes(ASTNodeType.METHOD_DECLARATION):
            parts = self._name_parts(node.name)
            if len(parts) > 1:
                groups[parts[0]].add(node.line)
        numbers: Set[int] = set()
        for lines in groups.values():
            if len(lines) > 1:
                numbers.update(lines)
        return sorted(numbers)
