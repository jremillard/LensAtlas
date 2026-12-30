"""Zoom lens, 14 elements, 3.82 to 149.39 mm, f/1.65 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d7, d14, d15, d17, d22, d24
    1: (2.31515, 0.52, 31.66, 5.56, 2.12, 1.98, 3.05),
    2: (12.9267, 25.61, 6.57, 1.98, 0.85, 7.29, 2.59),
    3: (30.2409, 31.12, 1.06, 0.67, 2.43, 1.87, 7.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.790957, -2.44765e-05, 1.56884e-07, -2.31065e-09, -3.06071e-12),
    17: (0.0, 0.000115112, -4.15838e-07, -8.6058e-11, 0.0),
    21: (-0.234811, -4.61556e-05, -2.127e-06, -1.92241e-08, 4.61138e-10),
    22: (0.0, -2.58984e-06, -1.88828e-06, 1.51967e-09, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d17, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (64.609, 1.4, 1.85478),  # 1
        (38.459, 5.06, 1.497),
        (290.666, 0.15, None),
        (40.05, 3.04, 1.59522),
        (157.406, 0.1, None),  # 5
        (32.512, 2.52, 1.59522),
        (68.128, d7, None),
        (62.804, 0.65, 2.001),
        (7.075, 4.71, None),
        (-22.167, 1.94, 1.95906),  # 10
        (-9.528, 0.45, 1.883),
        (32.706, 0.12, None),
        (16.243, 1.22, 1.92286),
        (40.881, d14, None),
        (INF, d15, None),  # 15
        (10.955, 5.37, 1.55332),
        (-21.087, d17, None),
        (9.788, 2.13, 1.48749),
        (29.249, 0.5, 2.001),
        (7.21, 2.46, None),  # 20
        (8.973, 3.53, 1.55332),
        (-17.677, d22, None),
        (-128.328, 0.4, 1.883),
        (6.353, d24, None),
        (12.655, 2.59, 1.66672),  # 25
        (-14.832, 2.38, None),
        (INF, 2.0, 1.51633),
        (INF, 0.5, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10338359B2/data-1")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
lens = build(table, epd=epd, angle=41.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
