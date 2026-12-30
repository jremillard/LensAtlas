"""Zoom lens, 11 elements, 5.15 to 98 mm, f/3.63 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d21
    1: (1.41873, 0.7, 21.06, 10.15, 3.05),
    2: (5.7115, 18.94, 3.51, 9.39, 13.79),
    3: (13.8614, 29.03, 1.05, 31.4, 1.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.212221, -0.000203046, 3.68336e-06, -2.91033e-07, -1.14353e-09),
    14: (40.1631, 0.000384141, 9.38372e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (36.445, 1.0, 1.90798),  # 1
        (24.37, 2.9, 1.497),
        (110.188, 0.2, None),
        (28.919, 2.3, 1.6968),
        (128.011, d5, None),  # 5
        (-208.104, 0.65, 1.804),
        (6.853, 3.75, None),
        (-16.32, 0.5, 1.6968),
        (52.484, 0.2, None),
        (16.058, 1.25, 1.95906),  # 10
        (53.416, d11, None),
        (INF, 1.02, None),
        (6.797, 2.2, 1.55332),
        (-28.714, 0.62, None),
        (8.404, 0.7, 1.90798),  # 15
        (5.333, 0.38, None),
        (9.268, 1.4, 1.48749),
        (11.609, d18, None),
        (16.435, 2.2, 1.7725),
        (-20.764, 0.5, 1.84666),  # 20
        (317.434, d21, None),
        (INF, 0.6, 1.51633),
        (INF, 1.85, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9453990B2/example-4")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=8.37)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.26)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
