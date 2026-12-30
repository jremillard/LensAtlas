"""Zoom lens, 11 elements, 28.973 to 135.27 mm, f/5.045 to 7.088. Optiland 0.7.1.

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
    1: (0.9, 17.765, 8.502, 40.418),
    2: (15.348, 9.137, 4.404, 56.153),
    3: (28.764, 0.984, 1.992, 65.684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.1271e-06, -5.6169e-08, 8.0716e-10, -3.5824e-12),
    21: (0.0, -4.973e-05, -1.5483e-07, 8.2867e-10, -9.0402e-12),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (124.526, 2.55, 1.80518),  # 1
        (52.919, 7.15, 1.48749),
        (-199.548, 0.2, None),
        (38.385, 4.78, 1.713),
        (105.494, d5, None),  # 5
        (186.556, 1.7, 1.7725),
        (14.288, 5.52, None),
        (-24.21, 1.35, 1.72916),
        (34.078, 0.2, None),
        (28.42, 2.8, 1.80809),  # 10
        (-117.525, d11, None),
        (INF, 1.0, None),
        (23.427, 2.8, 1.48749),
        (-51.616, 0.2, None),
        (29.917, 2.8, 1.48749),  # 15
        (-745.547, 0.7, None),
        (-29.394, 1.54, 1.84666),
        (-98.889, d18, None),
        (34.016, 5.0, 1.51633),
        (-26.263, 3.19, None),  # 20
        (-60.284, 1.7, 1.7859),
        (54.165, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-6")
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
