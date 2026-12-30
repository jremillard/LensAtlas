"""Zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d20, d22, d24, d26
    1: (7.77397, 65.865, 2.5, 12.261, 2.239, 8.01, 14.739511),
    2: (17.1233, 14.675, 9.999, 28.219, 3.776, 9.814, 19.85091),
    3: (23.2534, 2.075, 19.897, 17.697, 2.0, 11.61, 28.182299),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.1815e-06, 1.29143e-09, -4.45637e-13, 2.21668e-15, -6.349e-19),
    3: (0.0, -1.73423e-07, -4.20289e-10, 7.96941e-13, -4.23115e-16, 0.0),
    23: (0.0, 2.52053e-06, 5.96196e-09, 1.22687e-12, -9.60903e-15, 0.0),
    26: (0.0, -3.00816e-06, 2.06736e-09, 2.50057e-11, -4.88231e-14, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (200.0, 2.9, 1.74389),  # 1
        (28.4969, 14.488, None),
        (-5398.0521, 2.1, 1.69343),
        (36.6732, 8.665, 1.85),
        (187.903, d5, None),  # 5
        (91.7611, 6.648, 1.804),
        (-55.7166, 1.5, 1.84666),
        (-203.7508, 1.0, None),
        (42.9517, 1.5, 1.84666),
        (26.9325, 10.417, 1.59319),  # 10
        (-98.1277, d11, None),
        (INF, 2.82, None),
        (-45.5709, 1.3, 1.804),
        (57.2932, 0.868, None),
        (120.2007, 1.3, 1.71999),  # 15
        (23.415, 5.485, 1.80809),
        (-181.7727, 8.145, None),
        (-482.8882, 1.5, 1.902),
        (32.5158, 6.892, 1.59319),
        (-35.1691, d20, None),  # 20
        (47.0119, 6.5, 1.48749),
        (-168.6086, d22, None),
        (-111.3712, 8.5, 1.55332),
        (-71.1538, d24, None),
        (-29.2568, 1.5, 1.67798),  # 25
        (-86.3647, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11079577B2/example-7")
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
lens = build(table, epd=epd, angle=45.41)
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
