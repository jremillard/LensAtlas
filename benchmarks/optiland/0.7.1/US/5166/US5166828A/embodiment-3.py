"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.6 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d20
    1: (4.779, 13.561, 7.480754),
    2: (11.335, 7.005, 26.149243),
    3: (15.876, 2.464, 55.704154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.4771e-05, 1.0616e-07, 1.5501e-08, -1.8456e-10),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (19.816, 1.1, 1.834),  # 1
        (16.008, 0.5, None),
        (14.161, 2.56, 1.48749),
        (30.387, d4, None),
        (INF, 2.0, None),  # 5
        (-15.345, 0.86, 1.6516),
        (-78.019, 0.15, None),
        (15.513, 3.25, 1.6727),
        (16.02, 1.05, None),
        (103.135, 1.89, 1.60311),  # 10
        (-41.578, 0.2, None),
        (50.563, 1.0, 1.7552),
        (20.015, 4.17, 1.6516),
        (-20.641, d14, None),
        (-22.561, 2.37, 1.84666),  # 15
        (-17.246, 0.15, None),
        (-21.615, 1.51, 1.6516),
        (-540.923, 2.44, None),
        (-33.431, 1.76, 1.6516),
        (676.266, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166828A/embodiment-3")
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
