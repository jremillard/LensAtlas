"""Zoom lens, 10 elements, 6.28 to 21 mm, f/2.67 to 5.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d7, d16, d23
    1: (0.627998, 15.37846, 11.0, 9.07667, 0.990091),
    2: (1.15, 0.3, 10.52327, 17.55854, 0.99017),
    3: (2.09999, 0.3, 2.05746, 32.99488, 0.9904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6945, 1.0491e-05, 2.012e-07, -5.727e-12, -4.7854e-12),
    9: (-0.5922, -4.7407e-07, 3.2643e-08, 1.1549e-08, -1.9251e-10),
    17: (0.6047, -1.9841e-05, -4.0126e-07, 1.2777e-08, -1.2553e-10),
}  # fmt: skip


def rows(d6, d7, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (34.1403, 2.0, 1.8047),  # 1
        (8.2723, 6.0, None),
        (-30.361, 1.3, 1.497),
        (16.4423, 2.0, None),
        (22.2282, 2.7, 1.85026),  # 5
        (-212.2667, d6, None),
        (INF, d7, None),
        (INF, 0.5, None),
        (10.4486, 2.6, 1.60602),
        (-95.3055, 0.6, None),  # 10
        (11.7898, 3.0, 1.65844),
        (-14.5069, 0.9, 1.8044),
        (8.0271, 0.9, None),
        (30.7399, 0.9, 1.72342),
        (7.2443, 2.6, 1.497),  # 15
        (-18.3656, d16, None),
        (14.4548, 3.6, 1.60602),
        (-53.0, 0.9, 1.84666),
        (167.8106, 0.85672, None),
        (INF, 2.76, 1.5168),  # 20
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7227700B2/table-1")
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
lens = build(table, epd=epd, angle=43.64)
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
