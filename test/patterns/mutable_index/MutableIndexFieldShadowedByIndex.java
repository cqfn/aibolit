// SPDX-FileCopyrightText: Copyright (c) 2019-2026 Aibolit
// SPDX-License-Identifier: MIT

class MutableIndexFieldShadowedByIndex {
    int i;

    void mutableIndexFieldShadowedByIndex() {
        for (int i = 0; i < 3; i++) {
            this.i++;
        }
    }
}
