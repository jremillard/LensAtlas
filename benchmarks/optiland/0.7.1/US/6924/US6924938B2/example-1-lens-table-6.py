"""Zoom lens, 11 elements, 5.898 to 23.605 mm, f/2.79 to 3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.084, 12.884, 5.226, 1.001795),
    2: (5.946, 4.759, 8.702, 1.00209),
    3: (16.881, 0.91, 10.244, 1.0038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (47.18823, 0.000166302, -4.75304e-06, 9.68797e-08, -1.16785e-09),
    12: (0.40944, -0.000351364, -3.22505e-06, 1.56822e-07, -1.19092e-08),
    18: (-2.14701, 4.57066e-05, 8.65923e-06, -6.3464e-07, 2.42648e-08),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (43.992, 1.0, 1.84666),  # 1
        (24.879, 3.499, 1.56384),
        (125.477, 0.1, None),
        (22.003, 2.758, 1.788),
        (49.308, d5, None),  # 5
        (52.156, 0.8, 1.78472),
        (5.356, 4.31, None),
        (-9.221, 0.8, 1.497),
        (11.763, 1.532, 1.84666),
        (-44.183, d10, None),  # 10
        (INF, 0.245, None),
        (8.247, 2.509, 1.60342),
        (-25.143, 2.064, None),
        (15.998, 0.8, 1.834),
        (4.105, 2.812, 1.72),  # 15
        (-5.274, 0.816, 1.80518),
        (7.832, 1.209, None),
        (9.914, 3.565, 1.59551),
        (-15.402, d19, None),
        (INF, 1.98, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-1-lens-table-6")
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
