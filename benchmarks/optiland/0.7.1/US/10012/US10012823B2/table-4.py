"""Zoom lens, 9 elements, 2.22 to 14.49 mm, f/1.51 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d2, d8, d18, d20
    1: (1.4702, 0.23, 19.47, 1.0, 2.18164),
    2: (3.78723, 11.35, 3.79, 5.56, 2.18473),
    3: (4.52813, 9.6, 0.98, 10.12, 2.18717),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.000902943, 7.14054e-05, -1.22365e-06, 0.0, 0.0),
    4: (0.0, -0.000759752, 8.19542e-05, -4.1158e-07, 1.34611e-07, 0.0),
    10: (0.0, -0.00115131, -8.43653e-05, 7.80854e-06, -8.08848e-07, 2.83415e-08),
    11: (0.0, 0.000710733, -5.80347e-05, 6.64499e-06, -4.86651e-07, 2.23404e-08),
}  # fmt: skip


def rows(d2, d8, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.292, 1.5, 1.48749),  # 1
        (-88.629, d2, None),
        (28.4, 0.4, 1.85135),
        (7.009, 2.7, None),
        (-8.979, 0.4, 1.59522),  # 5
        (17.094, 0.15, None),
        (11.95, 0.95, 1.95906),
        (29.969, d8, None),
        (INF, -0.35, None),
        (4.467, 2.2, 1.55332),  # 10
        (-18.525, 0.15, None),
        (6.786, 1.4, 1.90043),
        (-30.931, 0.4, 1.85478),
        (3.216, 1.1, None),
        (5.792, 0.4, 1.497),  # 15
        (3.993, 0.25, None),
        (4.305, 1.45, 1.58144),
        (-111.628, d18, None),
        (INF, 0.8, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10012823B2/table-4")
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
lens = build(table, epd=epd, angle=45.3)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=10.1)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=6.2)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
