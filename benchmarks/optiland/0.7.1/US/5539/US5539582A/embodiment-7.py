"""Zoom lens, 7 elements, 28.8 to 101.9 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (17.162, 5.7, 14.118, 8.432836),
    2: (9.986, 5.7, 5.248, 35.11482),
    3: (2.3, 0.6, 3.1, 67.698997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.9926e-05, 3.3426e-07, -3.2306e-08, 5.9764e-10, -5.5497e-12),
    7: (0.0, 3.5204e-05, -8.204e-08, -1.8379e-08, 3.7274e-10, -4.1948e-12),
    13: (0.0, 3.3856e-05, -2.7886e-07, 8.9087e-09, -7.9899e-11, 3.5641e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (606.516, 1.1, 1.78831),  # 1
        (18.766, 2.05, None),
        (20.729, 4.8, 1.74),
        (57.757, d4, None),
        (INF, d5, None),  # 5
        (13.311, 3.8, 1.51728),
        (4989.519, 0.5, None),
        (-224.009, 4.05, 1.84666),
        (16.925, 1.25, None),
        (26.126, 3.8, 1.66446),  # 10
        (-22.103, 1.7, None),
        (INF, d12, None),
        (-46.488, 4.05, 1.5834),
        (-19.003, 3.5, None),
        (-11.902, 1.0, 1.72),  # 15
        (-104.983, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/embodiment-7")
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
