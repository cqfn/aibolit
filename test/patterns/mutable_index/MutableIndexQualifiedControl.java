// SPDX-FileCopyrightText: Copyright (c) 2019-2026 Aibolit
// SPDX-License-Identifier: MIT

class MutableIndexQualifiedControl {
    int i;

    void mutableIndexQualifiedControl() {
        for (this.i = 0; this.i < 3; this.i++) {
            new Object();
        }
    }
}
