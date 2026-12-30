"""Zoom lens, 10 elements, 29.03 to 78 mm, f/3.2 to 7.73. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19
    1: (8.6, 10.27, 7.741299),
    2: (4.48, 5.66, 22.97793),
    3: (0.6, 3.2, 44.60311),
}

ASPHERES = {  # surface: K, A4, A6
    10: (2.18347, 2.91183e-05, 2.13663e-07),
    14: (1.21531, 6.68984e-05, 4.38218e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-55.841, 1.0, 1.7725),  # 1
        (71.021, 0.9, None),
        (26.856, 1.0, 1.8061),
        (14.389, 1.84, None),
        (17.921, 5.0, 1.6727),  # 5
        (63.437, d6, None),
        (24.325, 3.5, 1.51633),
        (-2890.511, 0.3, None),
        (22.0, 2.0, 1.492),
        (23.0, 1.0, None),  # 10
        (39.561, 1.81, 1.72825),
        (13.827, 6.11, 1.51633),
        (-18.502, d13, None),
        (-26.0, 2.0, 1.492),
        (-28.0, 0.5, None),  # 15
        (-247.293, 5.5, 1.76182),
        (-36.325, 3.8, None),
        (-11.996, 1.2, 1.7725),
        (-3693.295, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-12")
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
