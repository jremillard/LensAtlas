"""Zoom lens, 16 elements, 20.6 to 34.24 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d19, d29
    1: (20.2, 2.31, 4.61, 37.534422),
    2: (8.09, 4.09, 2.82, 42.905643),
    3: (1.04, 5.88, 1.03, 48.276414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.49373e-06, -1.18567e-09, 1.43724e-12, 1.33815e-15),
}  # fmt: skip


def rows(d8, d13, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (70.0, 2.1, 1.7725),  # 1
        (21.341, 8.8, None),
        (125.838, 4.1, 1.63636),
        (-116.274, 2.6, None),
        (-62.43, 1.6, 1.883),  # 5
        (42.18, 3.48, None),
        (48.77, 3.5, 1.84666),
        (735.622, d8, None),
        (68.692, 1.2, 1.84666),
        (24.402, 4.8, 1.6516),  # 10
        (-46.504, 0.15, None),
        (25.828, 3.2, 1.60311),
        (139.036, d13, None),
        (INF, 1.5, None),
        (-69.328, 1.25, 1.6968),  # 15
        (39.129, 2.6, None),
        (-28.629, 1.0, 1.6968),
        (28.866, 4.0, 1.80518),
        (-45.737, d19, None),
        (64.338, 3.2, 1.6516),  # 20
        (-50.814, 1.06, 1.84666),
        (-70.713, 0.11, None),
        (63.309, 1.38, 1.74),
        (29.923, 2.33, None),
        (367.214, 2.8, 1.6968),  # 25
        (-43.677, 0.11, None),
        (-163.103, 6.35, 1.6516),
        (-16.479, 1.48, 1.84666),
        (-43.503, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000550A/example-12")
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
