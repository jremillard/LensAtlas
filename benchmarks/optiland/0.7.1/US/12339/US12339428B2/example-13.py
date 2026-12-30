"""Zoom lens, 20 elements, 24.72 to 194.094 mm, f/4.12 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d6, d14, d22, d28, d31, d35, d37
    1: (6.0, 1.5, 19.29037, 12.96315, 4.87593, 9.73283, 0.8, 10.600033),
    2: (8.77261, 17.37231, 11.03703, 6.13632, 4.10851, 17.32708, 10.49492, 10.600104),
    3: (16.6667, 39.57659, 4.56142, 3.05308, 5.56324, 18.95559, 19.59067, 10.600363),
    4: (29.8605, 56.44287, 1.16368, 1.47831, 1.90252, 24.19108, 27.50369, 10.600648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, 3.78774e-05, -4.14498e-07, 6.80734e-09, -6.10728e-11, 2.0806e-13),
    31: (0.0, -1.36815e-05, 2.49099e-07, -3.33308e-09, 2.73107e-11, -8.8099e-14),
    33: (0.0, 1.98989e-06, -1.03153e-08, 4.34935e-11, -1.04756e-13, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d28, d31, d35, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (183.1489, 1.7, 1.90366),  # 1
        (76.2993, 0.8845, None),
        (78.7954, 6.1936, 1.59319),
        (-594.6799, 0.1, None),
        (61.9988, 5.6077, 1.59319),  # 5
        (371.0839, d6, None),
        (190.1957, 1.1, 1.90265),
        (19.1266, 5.1112, None),
        (-52.1202, 1.0, 1.755),
        (58.184, 0.5132, None),  # 10
        (36.9591, 3.1252, 1.92286),
        (-69.4993, 0.6909, None),
        (-34.0835, 0.9, 1.816),
        (-15713.571, d14, None),
        (INF, 2.0, None),  # 15
        (40.7989, 2.3289, 1.90265),
        (-299.8253, 0.5, None),
        (38.9427, 1.0, 2.001),
        (21.5486, 3.5304, 1.57957),
        (-63.7114, 1.3676, None),  # 20
        (-35.4002, 1.0, 1.95375),
        (-265.5862, d22, None),
        (37.7375, 4.7476, 1.83481),
        (-37.5607, 1.0, 1.90366),
        (-325.9958, 0.1, None),  # 25
        (31.4406, 3.1004, 1.95375),
        (15.3849, 8.5803, 1.4971),
        (-42.341, d28, None),
        (572.4423, 3.1728, 1.84666),
        (-34.591, 1.0, 1.85135),  # 30
        (31.5461, d31, None),
        (-19.97, 1.4, 1.85135),
        (-28.8707, 0.1, None),
        (136.437, 3.576, 1.68376),
        (-114.797, d35, None),  # 35
        (-118.5432, 2.337, 1.5168),
        (-70.3002, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12339428B2/example-13")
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
lens = build(table, epd=epd, angle=42.9697)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
