"""Lens for one eye of a stereo endoscope, 10 elements, 1.997 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d18, d20
    1: (38.0, 0.43, 1.29),
    2: (60.0, 0.81, 0.91),
    3: (96.0, 1.19, 0.53),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00338719, 0.00154687),
    6: (0.0, 0.00220409, 0.0),
    10: (0.0, -0.00232878, 0.000118533),
    18: (0.0, 0.00519576, 0.000522167),
    20: (0.0, 0.00505269, -0.000280411),
}  # fmt: skip


def rows(d18, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.48, 1.76823),  # 1
        (INF, 0.29, None),
        (8.871, 0.48, 1.8061),
        (3.942, 0.68, None),
        (-3.489, 0.34, 1.7645),  # 5
        (4.269, 0.3, None),
        (21.441, 1.08, 1.883),
        (-2.754, 0.27, 1.52249),
        (-19.593, 0.29, None),
        (7.802, 0.77, 1.883),  # 10
        (-10.862, 0.21, None),
        (INF, 0.35, None),
        (17.863, 0.34, 1.84666),
        (3.027, 1.06, 1.883),
        (-5.756, 0.26, None),  # 15
        (-19.045, 0.29, 1.84666),
        (2.525, 1.06, 1.883),
        (-9.983, d18, None),
        (-5.582, 0.36, 1.6779),
        (-4.161, d20, None),  # 20
        (INF, 0.39, 1.51633),
        (INF, 0.01, 1.51),
        (INF, 0.39, 1.61061),
        (INF, 0.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-4")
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
print(json.dumps(out))
