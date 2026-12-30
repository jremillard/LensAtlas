"""Zoom lens, 20 elements, 20.406 to 156.87 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d28, d33, d39
    1: (0.903, 12.219, 27.437, 22.37, 2.831, 62.9877),
    2: (25.903, 12.777, 1.879, 22.37, 2.831, 62.8629),
    3: (0.903, 12.219, 27.437, 2.37, 22.831, 63.37266),
    4: (25.903, 12.777, 1.879, 2.37, 22.831, 62.87105),
}


def rows(d6, d11, d15, d28, d33, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (93.271, 2.2, 1.80518),  # 1
        (44.793, 0.38, None),
        (45.317, 7.2, 1.62135),
        (687.219, 0.1, None),
        (39.723, 6.5, 1.62135),  # 5
        (168.499, d6, None),
        (305.594, 1.35, 1.62135),
        (16.887, 4.853, None),
        (622.568, 1.0, 1.5168),
        (17.387, 4.0, 1.76182),  # 10
        (47.531, d11, None),
        (-34.827, 1.0, 1.62135),
        (1194.443, 0.992, None),
        (69.686, 1.5, 1.62135),
        (196.063, d15, None),  # 15
        (INF, 2.608, None),
        (71.726, 3.5, 1.66892),
        (-41.897, 0.554, None),
        (-30.58, 1.005, 1.74),
        (-61.979, 0.2, None),  # 20
        (104.099, 2.0, 1.5168),
        (122.615, 1.072, None),
        (106.463, 1.0, 1.74),
        (53.668, 2.501, None),
        (-102.225, 1.0, 1.805),  # 25
        (77.932, 0.35, None),
        (30.978, 1.815, 1.6),
        (31.935, d28, None),
        (-177.586, 4.0, 1.62041),
        (-30.959, 1.008, 1.80518),  # 30
        (-36.235, 0.098, None),
        (44.514, 4.536, 1.6),
        (-64.713, d33, None),
        (-53.602, 3.0, 1.56883),
        (-37.462, 0.563, None),  # 35
        (-33.731, 1.5, 1.76182),
        (-60.904, 0.132, None),
        (103.275, 1.001, 1.6),
        (70.86, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4080047A/table-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:15]))
out["f_d"] = focal_length(build(table[16:22]))
out["f_e"] = focal_length(build(table[22:28]))
out["f_f"] = focal_length(build(table[28:33]))
out["f_g"] = focal_length(build(table[33:39]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
