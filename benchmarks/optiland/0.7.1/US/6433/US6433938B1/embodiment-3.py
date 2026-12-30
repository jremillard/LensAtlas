"""Zoom lens, 11 elements, 28.974 to 135.273 mm, f/4.777 to 7.238. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d18, d22
    1: (0.941, 20.678, 7.247, 38.979),
    2: (16.799, 9.584, 3.371, 57.084),
    3: (34.904, 1.136, 0.981, 69.031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -4.8739e-07, -4.2944e-09, 2.9606e-10, 4.1414e-14),
    22: (0.0, 2.5331e-05, 1.03e-07, -6.3982e-10, 3.3047e-12),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (171.235, 2.7, 1.80518),  # 1
        (65.318, 7.0, 1.48749),
        (-233.902, 0.25, None),
        (47.467, 5.0, 1.741),
        (126.603, d5, None),  # 5
        (147.095, 1.75, 1.7725),
        (15.149, 5.44, None),
        (-30.189, 1.7, 1.72916),
        (34.694, 0.2, None),
        (28.963, 3.25, 1.84666),  # 10
        (-144.835, d11, None),
        (INF, 1.0, None),
        (30.63, 2.8, 1.48749),
        (-88.234, 0.25, None),
        (28.578, 2.8, 1.48749),  # 15
        (-368.468, 1.0, None),
        (-38.957, 1.54, 1.84666),
        (735.609, d18, None),
        (41.204, 5.6, 1.56384),
        (-39.891, 9.871, None),  # 20
        (-29.119, 1.7, 1.79952),
        (-55.173, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-3")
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
