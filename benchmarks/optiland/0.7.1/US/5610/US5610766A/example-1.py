"""Zoom lens, 17 elements, 29.338 to 103.831 mm, f/3.55 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d28, d32
    1: (1.0, 17.492, 12.469, 1.0, 36.003256),
    2: (14.091, 8.415, 4.576, 7.359, 46.168476),
    3: (27.587, 1.164, 0.711, 9.602, 58.837321),
}


def rows(d5, d14, d22, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (173.3134, 1.6, 1.84666),  # 1
        (76.093, 5.3653, 1.6516),
        (-306.47, 0.15, None),
        (40.3065, 3.8694, 1.48749),
        (110.5404, d5, None),  # 5
        (114.8394, 1.2, 1.7725),
        (17.2546, 4.7241, None),
        (-127.0125, 1.2, 1.83481),
        (35.4075, 3.2305, 1.7552),
        (-63.7779, 1.4523, None),  # 10
        (-29.648, 1.2, 1.6968),
        (67.256, 0.15, None),
        (38.8302, 1.6924, 1.84666),
        (140.6603, d14, None),
        (INF, 0.8, None),  # 15
        (72.9856, 1.7396, 1.804),
        (-202.8951, 0.15, None),
        (53.0123, 1.584, 1.7725),
        (100.5729, 0.15, None),
        (41.9891, 3.4021, 1.48749),  # 20
        (-39.4591, 0.9567, 1.84666),
        (21091.0872, d22, None),
        (41.6767, 2.2847, 1.7725),
        (77.8028, 0.15, None),
        (28.5724, 5.3303, 1.80518),  # 25
        (20.409, 3.1344, None),
        (203.5345, 2.2414, 1.51633),
        (-72.6527, d28, None),
        (-333.329, 2.7755, 1.7725),
        (-35.8091, 2.3014, None),  # 30
        (-20.7926, 1.5, 1.834),
        (-33.6046, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5610766A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
