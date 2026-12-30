"""Zoom lens, 10 elements, 1.1 to 1.71 mm, f/1.79 to 1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d8, d20
    1: (0.614525, 8.76, 1.2),
    2: (0.779006, 4.62, 1.75),
    3: (0.929348, 1.96, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.0018e-05, 1.82712e-08, 2.35765e-13, -3.60209e-24),
    2: (0.0, -0.000129434, -8.97572e-08, 1.32305e-19, 0.0),
    10: (0.0, -0.00042244, 3.70968e-06, 8.769e-06, 0.0),
    11: (0.0, 0.000245928, 3.92513e-05, 5.47609e-07, 0.0),
    19: (0.0, -0.0012252, 7.64747e-05, -3.004e-06, 0.0),
    20: (0.0, 0.000337174, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (39.667, 1.6, 1.6935),  # 1
        (8.95, 3.06, None),
        (15.084, 2.1, 1.883),
        (4.631, 3.59, None),
        (-15.499, 4.99, 1.9591),  # 5
        (-10.449, 0.3, None),
        (-8.476, 2.57, 1.6968),
        (-226.259, d8, None),
        (INF, 0.0, None),
        (-9.211, 2.53, 1.5533),  # 10
        (-7.092, 0.4, None),
        (8.077, 2.55, 1.804),
        (-105.426, 1.77, None),
        (7.852, 0.7, 1.9229),
        (3.361, 1.33, 1.5952),  # 15
        (9.409, 0.54, None),
        (14.364, 1.35, 1.497),
        (-10.733, 0.15, None),
        (114.942, 1.2, 1.5533),
        (-11.766, d20, None),  # 20
        (INF, 1.4, 1.5163),
        (INF, 0.41, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10120171B2/embodiment-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=87.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
