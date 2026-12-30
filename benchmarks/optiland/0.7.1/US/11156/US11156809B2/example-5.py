"""Lens for one eye of a stereo endoscope, 8 elements, 2.005 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d16, d18
    1: (47.4, 0.62, 1.77),
    2: (74.4, 0.96, 1.43),
    3: (135.3, 1.3, 1.09),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.158, 0.00228893, 0.0),
    12: (0.0, -0.00403825, 0.0),
    13: (0.0, 0.00233195, 0.000297252),
    17: (0.0, 0.00120236, -0.000376364),
    18: (0.0, 0.00263004, -0.000315932),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.68, 1.76823),  # 1
        (INF, 0.41, None),
        (5.543, 0.68, 1.883),
        (2.706, 1.35, None),
        (-5.999, 0.41, 1.72916),  # 5
        (5.069, 0.54, None),
        (-23.653, 1.87, 1.883),
        (-5.645, 0.14, None),
        (6.84, 2.14, 1.883),
        (-44.61, 0.41, None),  # 10
        (INF, 0.54, None),
        (-5.491, 1.35, 1.8061),
        (-3.788, 0.53, None),
        (33.574, 0.47, 1.92286),
        (3.653, 1.49, 1.7865),  # 15
        (-5.011, d16, None),
        (-10.86, 0.54, 1.883),
        (-8.339, d18, None),
        (INF, 0.54, 1.51633),
        (INF, 0.03, 1.51),  # 20
        (INF, 0.54, 1.61061),
        (INF, 0.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-5")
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
