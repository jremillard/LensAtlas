"""Zoom lens, 17 elements, 7.35 to 74.5 mm, f/3.61 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d23, d31, d33
    1: (2.03601, 1.2149, 13.8535, 3.1393, 2.5024, 1.853725),
    2: (5.09542, 15.5469, 4.0637, 1.7824, 17.9978, 1.853877),
    3: (13.3752, 29.0559, 0.9995, 1.3411, 20.154, 1.854351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.2233e-05, -2.7454e-06, 8.2135e-08, -3.2172e-09),
    20: (2.3604, 3.78e-05, 1.0338e-06, 7.3947e-08, -5.6406e-09),
    25: (-1.7362, 0.00013086, 1.6933e-06, -7.4165e-08, 1.7337e-09),
}  # fmt: skip


def rows(d5, d13, d23, d31, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (59.0197, 2.0, 1.85026),  # 1
        (29.4875, 7.5, 1.49782),
        (-1140.2527, 0.1, None),
        (28.3176, 4.0, 1.603001),
        (145.0, d5, None),  # 5
        (70.0, 1.0, 1.773766),
        (6.6128, 3.5, None),
        (-21.1315, 0.9, 1.816),
        (27.6417, 0.1, None),
        (13.4784, 3.0, 1.84666),  # 10
        (-16.7052, 0.4, None),
        (-12.6581, 0.9, 1.816),
        (44.0118, d13, None),
        (INF, 0.4, None),
        (12.5722, 2.0, 1.603001),  # 15
        (-31.9297, 0.1, None),
        (16.7784, 2.0, 1.49782),
        (-12.2167, 0.8, 1.755199),
        (INF, 1.5, None),
        (-24.4716, 0.9, 1.773766),  # 20
        (11.8063, 1.4, 1.805181),
        (37.9222, 1.0, None),
        (INF, d23, None),
        (17.006, 2.2, 1.6935),
        (-20.8111, 0.1, None),  # 25
        (19.28, 2.0, 1.48749),
        (-14.6984, 0.9, 1.804398),
        (23.2799, 8.0, None),
        (26.8129, 2.2, 1.48749),
        (-38.5349, 0.9, 1.749504),  # 30
        (-249.6411, d31, None),
        (INF, 2.0, 1.54437),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8498051B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=39.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
