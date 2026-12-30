"""Zoom lens, 15 elements, 17.5102 to 82.4514 mm, f/3.6056 to 5.76841. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d15, d19, d24, d26
    1: (4.85639, 1.0, 27.4284, 1.6558, 3.1, 16.0542, 14.950131),
    2: (7.68387, 15.3826, 11.9913, 2.7102, 7.2621, 11.8921, 14.950183),
    3: (14.2936, 27.5197, 1.0, 1.5644, 11.7759, 7.3786, 14.94961),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.68276e-06, -7.0177e-10, 0.0, 0.0),
    7: (0.0, 6.7085e-06, -1.69169e-07, 2.77845e-09, -2.11675e-11),
    15: (0.0, 8.00986e-05, 2.24469e-07, -7.00519e-10, 3.20233e-11),
    17: (0.0, -8.47688e-06, 2.0265e-07, -1.08409e-08, 2.03356e-10),
    26: (0.0, 7.93948e-06, -5.27311e-08, 1.48156e-11, 4.16705e-13),
}  # fmt: skip


def rows(d4, d10, d15, d19, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (47.2046, 1.2, 1.84666),  # 1
        (29.6988, 8.1043, 1.72916),
        (-489.5563, 0.1436, 1.5134),
        (-312.868, d4, None),
        (-277.3553, 0.95, 1.91082),  # 5
        (12.9773, 3.8376, None),
        (-35.4421, 1.2, 1.694),
        (31.6782, 0.15, None),
        (22.2216, 2.3852, 1.94595),
        (182.3018, d10, None),  # 10
        (13.5583, 3.0013, 1.68893),
        (66.9335, 0.15, None),
        (23.9304, 0.6, 1.90366),
        (9.5518, 3.4507, 1.5067),
        (315.4854, d15, None),  # 15
        (INF, 3.5, None),
        (31.8249, 3.2047, 1.587),
        (-10.701, 0.5, 1.84666),
        (-19.1989, d19, None),
        (60.6783, 0.6, 1.91082),  # 20
        (13.211, 2.191, None),
        (-10.4201, 0.5, 1.7725),
        (775.0351, 3.1907, 1.7495),
        (-12.0131, d24, None),
        (22.9093, 4.9523, 1.5067),  # 25
        (-448.7365, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8537249B2/embodiment-1")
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
lens = build(table, epd=epd, angle=34.9581)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.4609)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.1446)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
