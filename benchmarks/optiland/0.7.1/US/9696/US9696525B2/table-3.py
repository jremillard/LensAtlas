"""Zoom lens, 12 elements, 2.91 to 23.71 mm, f/1.51 to 3.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d2, d10, d20, d22, d26
    1: (1.92715, 1.71, 41.79, 1.36, 1.95, 3.62253),
    2: (4.82083, 24.84, 8.44, 11.6, 1.91, 3.62199),
    3: (5.94236, 15.52, 1.1, 29.48, 0.7, 3.59488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -6.61378e-05, -1.41031e-06, 3.4082e-08, -5.71142e-10),
    13: (0.0, 9.02773e-05, -1.134e-06, 3.03683e-08, -5.20683e-10),
    21: (0.0, 0.000640599, 7.69572e-06, 2.55381e-07, -1.66126e-08),
    22: (0.0, 0.000854693, 3.92456e-06, 4.26617e-07, -1.39766e-08),
}  # fmt: skip


def rows(d2, d10, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (25.293, 3.9, 1.63854),  # 1
        (29.828, d2, None),
        (26.303, 0.8, 2.001),
        (9.864, 6.14, None),
        (564.528, 0.7, 1.883),  # 5
        (19.687, 3.65, None),
        (-21.141, 0.7, 1.497),
        (39.568, 0.15, None),
        (28.677, 3.17, 1.95906),
        (-245.532, d10, None),  # 10
        (INF, 0.15, None),
        (10.789, 4.43, 1.4971),
        (-26.68, 0.15, None),
        (12.741, 0.5, 1.65412),
        (7.808, 0.47, None),  # 15
        (7.818, 1.95, 1.91082),
        (12.648, 0.97, None),
        (21.413, 0.45, 2.001),
        (6.194, 3.77, 1.497),
        (-28.064, d20, None),  # 20
        (-9.729, 3.0, 1.6935),
        (-10.45, d22, None),
        (-14.742, 1.15, 1.497),
        (-8.92, 1.0, None),
        (INF, 1.2, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9696525B2/table-3")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, angle=15.3)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, angle=7.46)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
