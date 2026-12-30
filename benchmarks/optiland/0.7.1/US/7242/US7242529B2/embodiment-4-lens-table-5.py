"""Zoom lens, 10 elements, 6.49 to 18.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.5, 10.2, 5.95, 3.75, 0.797833),
    2: (7.16, 3.54, 2.55, 7.15, 0.801747),
    3: (9.0, 1.7, 1.58, 8.12, 0.798571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -0.00014114, 1.0772e-06, -6.7295e-08, 0.0),
    19: (0.0, -0.00012281, -2.3454e-05, 8.7984e-07, -1.4301e-08),
    20: (0.0, 0.0013807, -3.2809e-05, 3.9492e-06, 0.0),
    21: (0.0, -0.0020327, -7.0278e-05, -5.4471e-06, 1.1988e-07),
    22: (0.0, -0.0015727, 6.9178e-06, -2.5869e-07, 5.4665e-09),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (20.593, 0.6, 1.84666),  # 1
        (9.136, 2.32, None),
        (INF, 4.84, 2.0033),
        (INF, 4.84, 2.0033),
        (INF, 0.2, None),  # 5
        (22.091, 1.93, 1.7725),
        (-20.302, d7, None),
        (-26.402, 0.5, 1.7725),
        (12.301, 0.64, None),
        (-27.111, 0.5, 1.6968),  # 10
        (7.638, 1.13, 1.84666),
        (37.195, d12, None),
        (INF, 0.85, None),
        (9.709, 1.69, 1.58913),
        (-290.463, d15, None),  # 15
        (6.545, 2.22, 1.72916),
        (29.601, 1.04, 1.92286),
        (6.552, 0.81, None),
        (7.44, 2.57, 1.5247),
        (21.276, d20, None),  # 20
        (-9.324, 3.97, 1.5247),
        (-7.739, 0.65, None),
        (INF, 0.8, 1.51633),
        (INF, 0.2, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242529B2/embodiment-4-lens-table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
