"""Zoom lens, 12 elements, 14 to 70 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d21, d23, d25
    1: (3.88889, 1.272, 19.335, 8.004, 2.803, 11.281, 1.076),
    2: (6.26, 6.723, 6.96, 6.147, 4.66, 22.494, 1.055),
    3: (12.2807, 20.278, 1.97, 7.344, 3.463, 22.266, 0.991),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 3.46391e-06, 1.77182e-07, -1.29219e-08),
    11: (0.0, -2.40172e-05, 1.56016e-07, -1.33631e-08),
    15: (0.0, -3.55272e-05, -1.25475e-07, 1.16889e-08),
    16: (0.0, 4.25279e-05, 2.18514e-07, 6.64296e-09),
    20: (0.0, -0.000155759, -3.96523e-06, 0.0),
    21: (0.0, -0.000106996, -2.97413e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (46.831, 1.8, 1.84666),  # 1
        (31.03, 5.572, 1.497),
        (179.398, 0.3, None),
        (27.841, 4.571, 1.6968),
        (87.175, d5, None),  # 5
        (156.065, 1.2, 1.91082),
        (9.247, 5.536, None),
        (-39.15, 0.8, 1.7725),
        (23.322, 0.501, None),
        (22.052, 2.974, 1.84666),  # 10
        (-42.991, 1.0, None),
        (-35.026, 0.8, 1.497),
        (-152.535, d13, None),
        (INF, 0.93, None),
        (10.953, 2.612, 1.73077),  # 15
        (-76.558, 1.646, None),
        (-324.973, 1.001, 1.90366),
        (7.913, 4.597, 1.497),
        (-21.398, d19, None),
        (-65.511, 2.648, 1.58313),  # 20
        (-18.281, d21, None),
        (-30.571, 1.0, 1.83481),
        (1223.683, d23, None),
        (INF, 4.2, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/table-6")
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
lens = build(table, epd=epd, angle=37.686)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=19.061)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=8.783)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
