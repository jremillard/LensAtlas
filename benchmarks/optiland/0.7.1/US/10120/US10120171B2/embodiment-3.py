"""Zoom lens, 10 elements, 1.2 to 1.89 mm, f/1.82 to 1.9. Optiland 0.7.1.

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
    1: (0.659341, 11.26, 1.08),
    2: (0.783784, 7.35, 1.52),
    3: (0.994737, 3.12, 2.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.22377e-05, 1.82712e-08, 2.35765e-13, -3.37364e-24),
    2: (0.0, -3.44432e-05, -8.97572e-08, 1.41517e-19, 0.0),
    10: (0.0, -0.000400476, 4.07202e-05, -5.55171e-07, 0.0),
    11: (0.0, 0.000169071, 1.97421e-05, 9.49605e-07, 0.0),
    19: (0.0, -9.82864e-05, 0.000123428, -2.57281e-06, 0.0),
    20: (0.0, 0.00147848, 0.000180671, 8.11635e-07, -9.10725e-10),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (35.606, 1.6, 1.6935),  # 1
        (11.925, 2.92, None),
        (27.17, 2.1, 1.883),
        (4.368, 3.33, None),
        (-12.781, 5.6, 1.9591),  # 5
        (-10.567, 0.25, None),
        (-9.241, 2.0, 1.6968),
        (-35.6, d8, None),
        (INF, 0.0, None),
        (-14.319, 2.2, 1.5533),  # 10
        (-9.932, 0.4, None),
        (10.62, 2.2, 1.804),
        (-32.86, 2.3, None),
        (9.588, 0.7, 1.9229),
        (3.902, 1.26, 1.5952),  # 15
        (7.69, 0.16, None),
        (6.691, 2.81, 1.497),
        (-8.779, 0.27, None),
        (53.378, 1.14, 1.5533),
        (331.544, d20, None),  # 20
        (INF, 1.4, 1.5163),
        (INF, 0.5, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10120171B2/embodiment-3")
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
lens = build(table, epd=epd, angle=88.7)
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
