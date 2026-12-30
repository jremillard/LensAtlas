"""Zoom lens, 11 elements, 4.64 to 61.17 mm, f/3.44 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d22, d26
    1: (1.34884, 0.9, 12.4583, 5.1924, 3.8891, 0.550128),
    2: (5.19057, 15.933, 1.7867, 5.5906, 12.4912, 0.546043),
    3: (9.97879, 22.0994, 0.4999, 19.6169, 2.2935, 0.532404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.4336, -0.000172762, -4.46945e-06, 0.0, 0.0),
    19: (0.0, 4.70223e-05, 5.7466e-07, 2.14665e-09, 8.73283e-10),
}  # fmt: skip


def rows(d5, d11, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (51.3271, 0.8, 1.92286),  # 1
        (31.24, 2.65, 1.49782),
        (-178.5385, 0.1, None),
        (22.5055, 2.05, 1.72916),
        (62.7756, d5, None),  # 5
        (-313.8859, 0.7, 1.883),
        (5.3812, 2.1, None),
        (-35.2565, 0.6, 1.883),
        (11.7404, 0.4, None),
        (9.568, 1.4, 1.94595),  # 10
        (61.9775, d11, None),
        (INF, 0.7, None),
        (4.9052, 1.5, 1.77377),
        (79.3207, 0.8, None),
        (10.9134, 0.5, 2.00069),  # 15
        (4.0389, 0.35, None),
        (7.9088, 1.5, 1.49782),
        (-27.7252, d18, None),
        (17.9009, 1.8, 1.77377),
        (-37.8473, 0.2, None),  # 20
        (-23.5026, 0.6, 1.84666),
        (-191.9692, d22, None),
        (INF, 0.21, 1.51633),
        (INF, 0.31, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8995064B2/example-3")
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
lens = build(table, epd=epd, angle=42.16)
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
