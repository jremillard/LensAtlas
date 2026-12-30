"""Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.81 to 4.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d19
    1: (0.763, 6.167, 4.725, 2.481, 1.296698),
    2: (4.276, 2.654, 3.282, 3.923, 1.297281),
    3: (6.13, 0.8, 0.8, 6.406, 1.296229),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00081725, -2.598e-05, -5.8984e-07),
    14: (0.0, -0.00088306, -2.3644e-05, 2.0302e-06),
}  # fmt: skip


def rows(d4, d8, d9, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (19.3944, 0.8788, 1.84666),  # 1
        (10.3662, 0.6339, None),
        (23.4331, 2.3028, 1.6968),
        (-18.469, d4, None),
        (-11.0045, 0.7798, 1.6968),  # 5
        (6.5858, 0.0314, None),
        (5.9201, 1.4682, 1.84666),
        (11.3887, d8, None),
        (INF, d9, None),
        (5.1881, 2.904, 1.6935),  # 10
        (-18.824, 0.9166, None),
        (17.0971, 0.6983, 1.84666),
        (4.0378, 1.3416, None),
        (5.6898, 1.7345, 1.6935),
        (14.6742, d15, None),  # 15
        (INF, 1.2, 1.51633),
        (INF, 3.3, 1.54771),
        (INF, 0.375, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260834A/example-1")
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
