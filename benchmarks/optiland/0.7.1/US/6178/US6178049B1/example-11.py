"""Zoom lens, 14 elements, 1 to 15.53 mm, f/1.65 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d35
    1: (0.18, 7.06, 3.13, 0.269092),
    2: (5.86, 1.38, 2.18, 1.217671),
    3: (6.94, 0.3, 3.15, 0.248749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (-11.42, -0.002587, 0.001357, 2.224e-05, -2.53e-05),
}  # fmt: skip


def rows(d5, d13, d21, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (13.255, 0.3, 1.84666),  # 1
        (6.913, 0.92, 1.603112),
        (-360.605, 0.04, None),
        (6.814, 0.58, 1.712995),
        (20.071, d5, None),  # 5
        (11.811, 0.16, 1.882997),
        (1.523, 0.62, None),
        (-4.581, 0.14, 1.882997),
        (10.887, 0.14, None),
        (3.642, 0.48, 1.84666),  # 10
        (-6.095, 0.01, None),
        (-6.929, 0.14, 1.772499),
        (18.541, d13, None),
        (INF, 0.4, None),
        (46.905, 0.18, 1.603112),  # 15
        (3.987, 0.44, None),
        (-5.638, 0.27, 1.60342),
        (-4.303, 0.04, None),
        (4.653, 0.87, 1.60342),
        (-4.356, 0.18, 1.805181),  # 20
        (-9.396, d21, None),
        (4.019, 0.81, 1.48749),
        (-6.241, 0.03, None),
        (-14.229, 0.18, 1.84666),
        (8.079, 0.04, None),  # 25
        (7.167, 0.65, 1.48749),
        (-4.952, 0.35, None),
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),
        (INF, 0.14, 1.55),  # 30
        (INF, 0.28, 1.52),
        (INF, 3.54, 1.58913),
        (INF, 0.1, 1.55),
        (INF, 0.14, 1.51633),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6178049B1/example-11")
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
