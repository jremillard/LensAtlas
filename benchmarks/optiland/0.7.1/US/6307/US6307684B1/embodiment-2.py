"""Zoom lens, 8 elements, 27.308 to 72.364 mm, f/4.53 to 10.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (2.57, 7.7, 5.8),
    2: (5.99, 3.99, 17.21),
    3: (10.63, 1.1, 36.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.31, -0.000306687, 5.89194e-06, -7.10315e-07, 2.84264e-08),
    12: (0.524, 0.00019691, 2.24386e-06, -3.06457e-08, 3.63029e-10),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.595, 2.63, 1.72),  # 1
        (36.942, 1.12, None),
        (43.047, 1.0, 1.84666),
        (16.988, d4, None),
        (INF, 0.64, None),  # 5
        (-10.489, 1.49, 1.755),
        (-30.286, 0.21, None),
        (19.885, 2.41, 1.48749),
        (-19.797, 0.37, None),
        (-83.248, 2.9, 1.56384),  # 10
        (-11.055, d11, None),
        (-13.377, 0.15, 1.52288),
        (-16.62, 2.55, 1.71736),
        (-12.597, 1.6, None),
        (-9.672, 1.3, 1.72916),  # 15
        (-165.291, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6307684B1/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
