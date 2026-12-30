"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (17.516, 47.031075),
    2: (9.117, 58.696817),
    3: (3.401, 73.693008),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.0746, -1.2025e-05, 5.2533e-08, -3.2581e-11),
    2: (0.0, -1.4468e-05, 8.7723e-08, 7.8426e-10),
    3: (-0.6684, -1.196e-05, 1.4748e-07, 6.0246e-10),
    4: (-0.04415, -5.1352e-05, 1.3347e-07, -1.3437e-09),
    5: (0.2368, -2.2771e-05, 3.6746e-08, -1.2825e-09),
    6: (-2.3009, 3.0913e-05, 4.5464e-08, -6.8843e-10),
    7: (1.6965, 0.00015665, -5.4318e-07, -1.7532e-08),
    8: (-1.2197, 0.00019799, 3.2779e-07, -5.7687e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (75.735, 1.053, 1.7856),  # 1
        (12.961, 4.981, None),
        (34.298, 3.212, 1.5834),
        (-789.341, d4, None),
        (11.984, 5.74, 1.51728),  # 5
        (-62.338, 4.287, None),
        (-20.125, 3.539, 1.7557),
        (-65.187, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-5")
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
