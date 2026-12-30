"""Zoom lens, 18 elements, 29 to 290 mm, f/3.5 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d23, d26, d33
    1: (2.11, 27.61, 2.96, 9.53, 39.084838),
    2: (30.89, 13.37, 4.12, 2.9, 75.642792),
    3: (69.54, 2.0, 4.28, 1.25, 90.672689),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.3779e-06, -1.2115e-08, 4.0615e-11, 0.0),
    31: (0.0, -4.2226e-05, 1.5022e-08, -7.3053e-10, 3.4799e-12),
}  # fmt: skip


def rows(d6, d15, d23, d26, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (93.961, 1.85, 1.80518),  # 1
        (62.29, 0.74, None),
        (64.574, 7.37, 1.497),
        (259.015, 0.2, None),
        (76.364, 6.9, 1.60311),  # 5
        (690.057, d6, None),
        (252.543, 0.12, 1.527),
        (162.0, 1.0, 1.83481),
        (18.83, 6.47, None),
        (-48.908, 0.9, 1.804),  # 10
        (65.265, 0.1, None),
        (36.636, 5.52, 1.84666),
        (-40.799, 1.22, None),
        (-25.965, 0.9, 1.816),
        (-214.548, d15, None),  # 15
        (INF, 0.5, None),
        (24.338, 5.16, 1.497),
        (-84.572, 0.62, None),
        (54.199, 2.64, 1.713),
        (-377.41, 0.1, None),  # 20
        (36.643, 4.67, 1.48749),
        (-32.804, 0.9, 1.80518),
        (95.185, d23, None),
        (-33.042, 2.8, 1.80518),
        (-17.653, 0.9, 1.804),  # 25
        (-106.916, d26, None),
        (37.654, 3.4, 1.51633),
        (-89.322, 0.1, None),
        (228.826, 2.6, 1.58144),
        (-55.281, 0.97, None),  # 30
        (-93.328, 0.35, 1.527),
        (-41.572, 0.9, 1.83481),
        (58.361, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6690519B2/embodiment-5")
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
