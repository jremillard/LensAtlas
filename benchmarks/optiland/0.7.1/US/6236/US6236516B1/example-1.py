"""Zoom lens, 15 elements, 24.84 to 82.02 mm, f/3.47 to 4.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d13, d19, d20, d24, d30
    1: (0.5, 5.88, 12.88, 0.4, 0.91, 10.37, 37.83681),
    2: (16.37, 7.17, 5.13, 2.86, 4.91, 3.91, 44.2884),
    3: (27.88, 8.63, 1.26, 6.22, 4.91, 0.55, 47.62779),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.49838e-06, -1.81594e-07, 5.9476e-09, -9.53007e-11),
}  # fmt: skip


def rows(d5, d7, d13, d19, d20, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (95.853, 1.2, 1.84666),  # 1
        (51.76, 6.68, 1.696797),
        (236.312, 0.12, None),
        (47.155, 4.95, 1.696797),
        (117.353, d5, None),  # 5
        (65.414, 1.4, 1.772499),
        (16.105, d7, None),
        (-199.205, 1.0, 1.772499),
        (19.068, 1.78, None),
        (21.697, 2.75, 1.805181),  # 10
        (481.337, 0.53, None),
        (-84.23, 0.8, 1.804),
        (102.399, d13, None),
        (INF, 0.2, None),
        (23.927, 0.8, 1.84666),  # 15
        (15.302, 3.77, 1.48749),
        (-60.23, 0.1, None),
        (30.012, 2.18, 1.712995),
        (-416.888, d19, None),
        (INF, d20, None),  # 20
        (-41.554, 2.41, 1.84666),
        (-15.258, 0.19, None),
        (-14.437, 0.8, 1.806098),
        (141.752, d24, None),
        (-425.228, 4.92, 1.48749),  # 25
        (-17.401, 0.12, None),
        (62.084, 3.47, 1.772499),
        (-46.077, 1.94, None),
        (-20.614, 1.1, 1.846658),
        (-143.561, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236516B1/example-1")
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
