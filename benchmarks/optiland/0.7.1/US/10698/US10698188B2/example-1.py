"""Zoom lens, 12 elements, 28.5 to 78.9 mm, f/3.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d18, d22
    1: (7.91667, 1.5, 22.13, 4.0, 5.0, 20.94),
    2: (9.84, 17.68, 10.0, 5.3, 3.7, 31.53),
    3: (14.0893, 33.08, 2.5, 6.0, 3.0, 42.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.2707e-06, -8.695e-09, 2.5144e-11, -2.724e-14),
    22: (0.0, 1.4584e-05, 1.5501e-08, 3.0916e-11, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d18, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (69.8451, 1.7, 1.84666),  # 1
        (49.2913, 6.13, 1.6968),
        (330.0, d3, None),
        (79.1, 1.35, 1.755),
        (16.5989, 7.79, None),  # 5
        (-50.9281, 1.3, 1.72916),
        (109.884, 0.1, None),
        (30.8619, 3.36, 1.84666),
        (104.8439, d9, None),
        (123.7807, 2.52, 1.5186),  # 10
        (-38.2947, d11, None),
        (INF, 0.5, None),
        (16.5221, 4.0, 1.59319),
        (-32.3462, 1.44, 1.84666),
        (221.1481, 4.0, None),  # 15
        (-154.6423, 2.69, 1.64769),
        (-14.3173, 1.26, 1.60738),
        (30.5152, d18, None),
        (32.4553, 5.03, 1.48749),
        (-26.6257, 3.96, None),  # 20
        (-12.7834, 1.5, 1.7725),
        (-26.6557, d22, None),
        (INF, 2.0, 1.5168),
        (INF, 0.1, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10698188B2/example-1")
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
lens = build(table, epd=epd, angle=38.2)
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
