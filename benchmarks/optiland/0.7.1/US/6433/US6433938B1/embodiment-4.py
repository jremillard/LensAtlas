"""Zoom lens, 11 elements, 28.973 to 135.305 mm, f/4.726 to 7.104. Optiland 0.7.1.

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
    1: (0.9, 20.73, 11.191, 42.479),
    2: (16.536, 9.705, 5.179, 60.445),
    3: (32.97, 1.137, 2.199, 73.393),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.0861e-07, 1.5585e-08, -3.2655e-11, 2.666e-12),
    21: (0.0, -3.7356e-05, -5.9313e-08, -1.3911e-10, 8.6456e-13),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (168.068, 2.7, 1.80518),  # 1
        (65.291, 6.9, 1.48749),
        (-184.746, 0.2, None),
        (43.593, 4.78, 1.713),
        (105.776, d5, None),  # 5
        (131.052, 1.75, 1.7725),
        (15.268, 5.65, None),
        (-25.195, 1.5, 1.72916),
        (52.349, 0.2, None),
        (35.965, 2.9, 1.80809),  # 10
        (-103.144, d11, None),
        (INF, 1.0, None),
        (43.288, 2.8, 1.48749),
        (-54.349, 0.2, None),
        (31.339, 2.8, 1.48749),  # 15
        (-202.719, 2.634, None),
        (-39.405, 1.54, 1.84666),
        (-312.358, d18, None),
        (24.576, 5.9, 1.51633),
        (-33.149, 2.594, None),  # 20
        (315.704, 1.7, 1.75512),
        (27.892, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-4")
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
