"""Zoom lens, 10 elements, 16.48 to 48.5 mm, f/3.52 to 6.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d18
    1: (4.68182, 24.58, 5.33, 3.55, 9.907135),
    2: (6.88976, 6.37, 11.53, 9.06, 9.931461),
    3: (7.68621, 2.0, 14.97, 13.53, 9.921469),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.03793e-05, 7.56897e-08, -3.47835e-10, 4.74887e-13),
    6: (0.0, -5.40717e-06, -1.52719e-07, 3.78212e-09, -3.33602e-11),
    13: (0.0, -0.000153164, 4.41893e-07, -9.85968e-08, 2.04214e-09),
    15: (0.0, 2.96657e-05, -2.21789e-07, 1.10487e-08, -4.19378e-11),
    16: (0.0, 6.42683e-05, -2.63833e-07, 5.05296e-09, -2.2435e-11),
}  # fmt: skip


def rows(d5, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (234.3978, 1.2, 1.83481),  # 1
        (13.5837, 0.2, 1.56093),
        (12.584, 4.97, None),
        (19.3856, 2.47, 1.92286),
        (30.2795, d5, None),  # 5
        (12.262, 1.0, 1.83441),
        (7.4723, 3.3, 1.755),
        (37.8448, 1.5, None),
        (INF, 2.1, None),
        (10.8585, 0.7, 1.953747),  # 10
        (7.48, 4.0, 1.496997),
        (48.788, 1.4, None),
        (-222.1192, 0.9, 1.801387),
        (322.4924, d14, None),
        (-22.1912, 1.0, 1.801387),  # 15
        (150.0, d16, None),
        (-140.0701, 4.15, 1.953747),
        (-28.8384, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-2")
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
lens = build(table, epd=epd, angle=44.0)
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
