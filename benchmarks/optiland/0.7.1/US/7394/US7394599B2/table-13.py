"""Zoom projection lens, 13 elements, 15.92 to 30.85 mm, f/2.29 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d21, d25
    1: (1.28, 25.65, 34.0, 0.5029274),
    2: (5.11, 9.27, 46.55, 0.5064653),
    3: (1.04, 1.07, 58.82, 0.5083833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-25.0855, 4.26023e-05, -8.71624e-08, 4.27111e-10, -1.00034e-12, 1.88512e-15),
    16: (-47.1663, 1.63948e-05, 7.99297e-08, -1.11084e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (217.308, 2.5, 1.48749),  # 1
        (-247.782, d2, None),
        (66.694, 2.0, 1.8061),
        (13.492, 5.11, None),
        (-58.379, 5.02, 1.6968),  # 5
        (44.696, 4.8, 1.69895),
        (-44.202, 2.07, None),
        (-14.497, 4.61, 1.8042),
        (-33.946, 0.2, None),
        (375.183, 2.67, 1.8061),  # 10
        (-60.404, d11, None),
        (30.076, 5.11, 1.64),
        (-79.689, 8.36, None),
        (-26.874, 1.0, 1.744),
        (26.703, 4.31, 1.51633),  # 15
        (-72.169, 0.2, None),
        (40.171, 7.04, 1.497),
        (-23.33, 3.83, None),
        (-469.497, 1.21, 1.8042),
        (21.489, 8.12, 1.48749),  # 20
        (-30.814, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7394599B2/table-13")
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
