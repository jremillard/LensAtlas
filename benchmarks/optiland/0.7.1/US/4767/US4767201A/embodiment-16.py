"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.00780476, 0.00315832, 0.0, -7.66356e-07, -1.74668e-07, 3.54579e-09, 1.44634e-10, 3.29743e-12, 6.57642e-14, 1.26429e-15),
    6: (-0.0247636, 0.000330124, 0.0, 1.17172e-07, 3.92609e-09, 7.15251e-11, 1.02301e-12, 1.29894e-14, 0.0, 1.75108e-18),
    8: (-1.16547, 0.00100707, -5.21807e-06, -5.18492e-06, -2.10518e-07, 7.36724e-10, 4.91282e-11, -1.08889e-11, -1.40018e-13, -7.25212e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.32, 8.33, 1.60311),  # 1
    (55.337, 3.24, None),
    (-54.13, 1.62, 1.84666),
    (96.987, 3.64, None),
    (73.386, 6.33, 1.62004),  # 5
    (-47.064, 21.79, None),
    (-17.232, 2.59, 1.51633),
    (-27.933, 45.99, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-16")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
