"""Zoom lens, 9 elements, 6.28 to 21 mm, f/2.68 to 5.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d7, d15, d22
    1: (0.628004, 15.89963, 11.03712, 8.5756, 0.989986),
    2: (1.15001, 0.34444, 11.03712, 17.05747, 0.989978),
    3: (2.10001, 0.3, 2.61574, 32.49381, 0.989972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6667, 1.4126e-05, 2.1795e-07, 5.1573e-11, 1.618e-12),
    9: (-1.0149, 1.6955e-06, -7.1764e-08, 3.0441e-09, -4.1977e-11),
    16: (0.2219, -4.7003e-06, -1.5328e-07, 1.0209e-08, -9.8141e-11),
}  # fmt: skip


def rows(d6, d7, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (33.26, 2.2, 1.754),  # 1
        (8.2752, 6.4, None),
        (-36.5301, 1.3, 1.497),
        (16.3217, 2.2, None),
        (21.407, 2.7, 1.85026),  # 5
        (372.1116, d6, None),
        (INF, d7, None),
        (INF, 0.5, None),
        (11.0529, 2.6, 1.58332),
        (-63.4954, 0.6, None),  # 10
        (18.0254, 5.1998, 1.762),
        (-46.1146, 0.9, 2.0033),
        (8.6064, 0.9, None),
        (29.3683, 2.2, 1.497),
        (-17.4089, d15, None),  # 15
        (15.4428, 3.9, 1.60602),
        (-51.213, 1.0, 1.84666),
        (452.1588, 1.2232, None),
        (INF, 1.72, 1.5168),
        (INF, 0.764, None),  # 20
        (INF, 0.5, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7227700B2/example-9")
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
lens = build(table, epd=epd, angle=43.65)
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
