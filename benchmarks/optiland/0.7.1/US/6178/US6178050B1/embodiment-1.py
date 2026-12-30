"""Zoom lens, 11 elements, 45.946 to 77.2 mm, f/4 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d15, d21
    1: (INF, 9.21, 1.2, 12.65, 19.96),
    2: (INF, 9.21, 1.2, 8.56, 30.8),
    3: (INF, 9.21, 1.2, 2.03, 59.47),
    4: (2360.2, 8.79, 1.62, 12.65, 19.96),
    5: (2353.5, 8.79, 1.62, 8.56, 30.8),
    6: (2331.3, 8.79, 1.62, 2.03, 59.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.191e-09, -1.025e-08, 9.042e-11),
    14: (0.0, 1.497e-05, 5.57e-08, -1.486e-10),
    16: (0.0, -7.854e-07, 4.876e-09, -1.834e-12),
}  # fmt: skip


def rows(d8, d14, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (83.338, 2.0, 1.70806),  # 1
        (19.136, 5.48, None),
        (268.777, 2.6, 1.49),
        (-230.525, 0.42, None),
        (50.393, 3.2, 1.61969),  # 5
        (103.402, 5.37, None),
        (19.412, 3.2, 1.67243),
        (25.22, d8, None),
        (27.989, 3.64, 1.51639),
        (-31.18, 1.4, 1.80518),  # 10
        (492.794, 2.12, None),
        (-390.209, 1.2, 1.741),
        (38.197, 2.88, 1.7427),
        (-31.694, d14, None),
        (INF, d15, None),  # 15
        (-98.72, 3.7, 1.60025),
        (-25.068, 0.97, None),
        (-41.182, 1.6, 1.7784),
        (-106.824, 5.0, None),
        (-18.604, 2.0, 1.77874),  # 20
        (-88.731, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6178050B1/embodiment-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
