"""Zoom lens, 8 elements, 38.8047 to 110.5116 mm, f/4.3 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d11, d15
    1: (1.8467, 5.2744, 18.2712, 10.6744),
    2: (13.8498, 2.1059, 7.2857, 30.9922),
    3: (15.8647, 1.507, 1.8837, 56.2388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -5.2951e-05, 6.256e-07, -2.317e-08, 3.9648e-10),
    12: (0.0, 1.6089e-05, -8.0269e-08, 9.7383e-10, -1.3151e-12),
}  # fmt: skip


def rows(d3, d7, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (26.0869, 3.893, 1.5186),  # 1
        (-77.9184, 1.381, 1.86074),
        (-374.3615, d3, None),
        (-35.9139, 1.256, 1.7481),
        (12.8896, 0.879, None),  # 5
        (14.1455, 1.884, 1.86074),
        (33.2668, d7, None),
        (INF, 2.512, None),
        (26.2085, 4.019, 1.5186),
        (-8.5578, 1.507, 1.80518),  # 10
        (-13.0283, d11, None),
        (-34.9909, 2.888, 1.80518),
        (-21.7564, 4.019, None),
        (-14.2192, 1.507, 1.77279),
        (-133.1266, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6031669A/numerical-example-1")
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
