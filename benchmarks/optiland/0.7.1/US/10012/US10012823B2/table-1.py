"""Zoom lens, 8 elements, 2.18 to 9.4 mm, f/1.45 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d2, d8, d16, d18
    1: (1.50345, 0.75, 12.17, 1.5, 2.25844),
    2: (3.21354, 6.73, 3.56, 4.13, 2.26598),
    3: (3.91667, 6.67, 0.99, 6.77, 2.26811),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00155023, -5.03207e-05, 5.29481e-06, -5.55677e-07, -8.06402e-09),
    11: (0.0, 0.00141613, -4.31609e-05, 7.08586e-06, -5.73409e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (17.446, 1.5, 1.48749),  # 1
        (-86.687, d2, None),
        (-25.107, 0.4, 1.90043),
        (4.734, 1.88, None),
        (-6.754, 0.4, 1.69895),  # 5
        (51.104, 0.15, None),
        (19.0, 0.97, 1.95906),
        (-17.524, d8, None),
        (INF, -0.35, None),
        (4.204, 1.97, 1.55332),  # 10
        (-12.307, 0.15, None),
        (7.707, 1.51, 1.804),
        (-16.8, 0.4, 1.90366),
        (3.31, 0.91, None),
        (5.599, 1.42, 1.497),  # 15
        (-6.979, d16, None),
        (INF, 0.8, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10012823B2/table-1")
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
lens = build(table, epd=epd, angle=45.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=14.4)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=9.53)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
