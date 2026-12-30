"""Zoom lens, 13 elements, 5.09 to 78 mm, f/3.36 to 6.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18

POSITIONS = {  # entrance pupil diameter, d5, d11, d15, d23, d25, d27
    1: (1.51488, 0.45, 7.05, 14.58, 2.48, 6.54, 7.05),
    2: (4.47732, 10.25, 1.12, 4.31, 12.75, 2.88, 10.71),
    3: (12.6214, 18.2, 0.7, 0.35, 16.71, 11.35, 2.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.196362, -8.26678e-05, -4.26762e-06, 1.2523e-07, -3.66704e-09),
    16: (-0.450739, 7.59534e-05, -1.46153e-06, 5.28809e-08, 6.36279e-15),
    17: (-75.9766, 0.000112454, -5.89864e-06, 1.80039e-07, -4.1269e-09),
    21: (-28.2583, -0.000109884, -6.24161e-06, -2.01055e-07, -3.18092e-09),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (34.863, 0.85, 1.90798),  # 1
        (19.825, 4.1, 1.497),
        (186.233, 0.05, None),
        (22.087, 2.15, 1.7725),
        (128.649, d5, None),  # 5
        (146.331, 0.7, 1.85135),
        (7.003, 3.8, None),
        (-12.046, 0.4, 1.883),
        (41.033, 0.15, None),
        (22.994, 1.75, 1.95906),  # 10
        (-31.289, d11, None),
        (INF, 8.5, 1.8061),
        (INF, 1.0, None),
        (-12.019, 0.5, 1.48749),
        (-19.774, d15, None),  # 15
        (8.155, 1.9, 1.55332),
        (-72.093, 0.8, None),
        (INF, 1.0, None),
        (10.647, 0.6, 1.93967),
        (7.969, 1.4, None),  # 20
        (61.797, 2.7, 1.58313),
        (-6.235, 0.5, 1.83481),
        (-15.519, d23, None),
        (-35.736, 0.5, 1.53172),
        (32.997, d25, None),  # 25
        (15.263, 2.1, 1.48749),
        (-35.938, d27, None),
        (INF, 0.8, 1.51633),
        (INF, 2.1, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9453990B2/example-5")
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
lens = build(table, epd=epd, angle=10.59)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=2.84)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
