"""Zoom lens, 25 elements, 9 to 378.05 mm, f/1.75 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 26
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d18, d25, d44
    1: (3.4, 0.49, 178.06, 3.3, 10.45209),
    2: (62.4, 27.32, 88.65, 6.87, 10.45645),
    3: (99.4, 18.23, 52.26, 15.35, 10.45724),
    4: (120.6, 1.12, 26.89, 36.64, 10.44447),
    5: (128.23, 0.36, 0.31, 56.34, 10.46183),
}


def rows(d8, d15, d18, d25, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (226.496, 5.5, 1.76168),  # 1
        (146.041, 1.55, None),
        (144.757, 25.11, 1.43496),
        (-3122.507, 0.3, None),
        (273.595, 11.52, 1.43496),  # 5
        (4200.517, 0.3, None),
        (136.633, 13.58, 1.49845),
        (429.148, d8, None),
        (530.48, 2.0, 1.82017),
        (38.869, 7.26, None),  # 10
        (-78.639, 1.8, 1.77621),
        (78.715, 4.99, None),
        (-68.231, 1.8, 1.77621),
        (46.875, 5.82, 1.93306),
        (-553.115, d15, None),  # 15
        (379.132, 1.8, 1.77621),
        (89.593, 6.49, 1.51825),
        (-94.986, d18, None),
        (159.079, 8.9, 1.49845),
        (-76.724, 0.3, None),  # 20
        (85.213, 2.5, 1.85501),
        (46.582, 10.98, 1.49845),
        (-231.103, 0.3, None),
        (59.757, 7.34, 1.48915),
        (265.186, d25, None),  # 25
        (INF, 2.39, None),
        (-98.164, 1.8, 1.79013),
        (28.441, 4.42, 1.81265),
        (115.232, 6.53, None),
        (-23.707, 1.6, 1.73234),  # 30
        (37.887, 9.8, 1.59911),
        (-25.116, 27.89, None),
        (-69.03, 5.13, 1.48915),
        (-29.08, 0.2, None),
        (-55.763, 2.2, 1.79013),  # 35
        (37.272, 7.65, 1.50349),
        (-54.294, 1.1, None),
        (98.853, 7.58, 1.55099),
        (-28.012, 2.2, 1.81265),
        (-94.808, 0.2, None),  # 40
        (68.271, 5.66, 1.51977),
        (-63.115, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084721A/embodiment-8")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
