"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.89 to 5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.20249, 16.00687, 4.37324, 0.524691),
    2: (2.19997, 7.02922, 9.3507, 0.524387),
    3: (4.125, 1.97863, 18.95634, 0.523467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8611, 0.00023892, 5.6832e-06, -1.3595e-07, 1.8543e-09),
    6: (-0.6512, -6.0668e-05, 0.0, 0.0, 0.0),
    13: (1.8933, -4.1211e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (40.6181, 1.1, 1.8208),  # 1
        (4.8246, 2.9, None),
        (9.6817, 1.75, 1.92286),
        (17.237, d4, None),
        (INF, 0.4, None),  # 5
        (6.4947, 1.6, 1.76802),
        (-87.5174, 0.3, None),
        (9.588, 1.75, 1.755),
        (-11.6669, 0.6, 1.90366),
        (4.553, 0.8, None),  # 10
        (66.439, 1.3, 1.48749),
        (-10.6099, d12, None),
        (15.0725, 1.7, 1.49782),
        (-54.3714, 3.50407, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-9")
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
lens = build(table, epd=epd, angle=38.65)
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
