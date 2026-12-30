"""Zoom lens, 9 elements, 6.28 to 12.4 mm, f/2.04 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d21
    1: (0.628001, 14.1584, 3.87203, 0.990052),
    2: (0.82, 8.64853, 6.60367, 0.990051),
    3: (1.24, 2.54436, 12.57914, 0.990028),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4464, -2.1841e-05, -1.9596e-07, 1.2263e-08, -4.5984e-10),
    8: (-0.3976, -0.00012475, 1.0008e-07, 0.0, 0.0),
    9: (-11.3826, 1.8613e-05, 7.5599e-07, 0.0, 0.0),
    15: (1.7379, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (21.0338, 1.5, 1.754),  # 1
        (5.9416, 5.2, None),
        (-28.1184, 1.0, 1.497),
        (22.102, 0.8, None),
        (17.1037, 2.3, 1.85026),  # 5
        (253.088, d6, None),
        (INF, 0.5, None),
        (8.9736, 3.0, 1.58332),
        (-19.9349, 0.5, None),
        (21.6625, 3.2063, 1.603),  # 10
        (-55.703, 0.8, 1.79504),
        (7.3512, 1.0, None),
        (-34.8392, 2.1, 1.497),
        (-8.9814, d14, None),
        (17.9579, 3.5, 1.58332),  # 15
        (-27.1609, 1.0, 1.80809),
        (-86.6139, 2.43436, None),
        (INF, 1.72, 1.5168),
        (INF, 0.7071, None),
        (INF, 0.5, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7227700B2/example-8")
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
lens = build(table, epd=epd, angle=43.165)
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
