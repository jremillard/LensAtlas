"""Lens for one eye of a stereo endoscope, 11 elements, 1.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.096  # no value depends on it

POSITIONS = {  # object distance, d19, d21
    1: (28.0, 0.37, 1.75),
    2: (48.0, 0.92, 1.2),
    3: (82.0, 1.47, 0.65),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00558907, 0.0039511),
    11: (0.0, -0.00168689, 0.0),
    16: (0.0, -0.00075688, 0.0),
    17: (0.0, -0.00186174, 0.0),
    19: (0.0, 0.00611973, 0.0),
    21: (0.0, 0.00249472, 0.0),
}  # fmt: skip


def rows(d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.46, 1.76823),  # 1
        (INF, 0.28, None),
        (INF, 0.46, 1.883),
        (4.503, 0.65, None),
        (-3.438, 0.28, 1.64),  # 5
        (3.997, 0.23, None),
        (19.148, 0.75, 1.883),
        (-5.571, 0.28, 1.497),
        (88.858, 0.65, 1.883),
        (-31.612, 0.53, None),  # 10
        (9.769, 0.65, 1.883),
        (-9.207, 0.28, None),
        (INF, 0.28, None),
        (5.891, 0.32, 1.92286),
        (2.706, 1.11, 1.8061),  # 15
        (-6.303, 0.37, None),
        (13.686, 0.74, 1.8061),
        (-3.236, 0.28, 1.84666),
        (20.792, d19, None),
        (-4.524, 0.37, 1.8061),  # 20
        (-3.783, d21, None),
        (INF, 0.37, 1.51633),
        (INF, 0.02, 1.51),
        (INF, 0.37, 1.61061),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
