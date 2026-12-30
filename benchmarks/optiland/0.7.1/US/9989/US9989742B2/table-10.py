"""Zoom lens, 12 elements, 7.2 to 13.6 mm, f/3.55 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d2, d9, d11, d21
    1: (2.02817, 2.002, 14.725, 5.585, 8.95),
    2: (2.38961, 6.557, 8.893, 4.566, 11.247),
    3: (2.98901, 9.751, 1.6, 3.468, 16.443),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-2.1413, 0.000264855, -1.3881e-06, 1.32889e-08, -6.76083e-11),
    6: (-5.2267, 0.000273709, -1.40274e-06, 1.65481e-08, -4.59585e-11),
    21: (-0.2452, 0.000141639, 1.03122e-06, -6.77508e-09, 2.70786e-10),
}  # fmt: skip


def rows(d2, d9, d11, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (44.7198, 7.4084, 1.5168),  # 1
        (85.2163, d2, None),
        (40.9646, 1.6, 1.69412),
        (9.2893, 8.51, None),
        (-185.386, 1.0, 1.77387),  # 5
        (13.9269, 4.1, None),
        (59.8385, 1.0, 1.49782),
        (14.0189, 3.55, 1.834),
        (123.5879, d9, None),
        (79.9753, 1.35, 1.58144),  # 10
        (-39.3744, d11, None),
        (INF, 0.8, None),
        (13.2562, 2.0, 1.49782),
        (-15.04, 0.8, 1.744),
        (26.7221, 1.33, None),  # 15
        (13.3337, 0.8, 1.85026),
        (10.0972, 3.15, 1.5168),
        (-24.7694, 4.44, None),
        (53.6117, 4.0, 1.49782),
        (-10.0893, 1.0, 1.77387),  # 20
        (-46.0788, d21, None),
        (INF, 2.79, 1.5168),
        (INF, 2.162, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9989742B2/table-10")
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
lens = build(table, epd=epd, angle=48.435)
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
