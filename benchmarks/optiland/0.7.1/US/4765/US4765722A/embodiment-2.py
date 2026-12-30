"""Zoom lens, 23 elements, 24 to 275 mm, f/1.8 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d18, d29, d40
    1: (0.56, 121.0, 2.27, 45.08, 15.46585),
    2: (51.4, 60.31, 12.12, 45.08, 15.72595),
    3: (91.05, 9.25, 23.53, 49.55, 11.45905),
    4: (114.36, 7.39, 2.08, 45.08, 15.51576),
}


def rows(d7, d15, d18, d29, d40):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (206.936, 4.5, 1.80454),  # 1
        (118.413, 4.0, None),
        (118.361, 20.0, 1.49782),
        (-202.417, 4.5, 1.80454),
        (-336.044, 0.2, None),  # 5
        (139.484, 11.5, 1.49782),
        (1028.233, d7, None),
        (76.219, 3.5, 1.713),
        (49.804, 6.4, None),
        (-265.398, 5.5, 1.62004),  # 10
        (-52.105, 1.8, 1.59319),
        (104.322, 6.5, None),
        (-53.883, 1.8, 1.59319),
        (50.678, 5.5, 1.72825),
        (174.235, d15, None),  # 15
        (-73.17, 2.2, 1.79668),
        (99.202, 5.5, 1.7847),
        (-358.046, d18, None),
        (-396.866, 2.6, 1.78797),
        (280.141, 10.0, 1.49782),  # 20
        (-64.951, 0.2, None),
        (306.126, 7.8, 1.49782),
        (-128.834, 0.2, None),
        (104.408, 7.4, 1.49782),
        (-507.418, 0.2, None),  # 25
        (49.839, 9.7, 1.44679),
        (-636.197, 12.751, None),
        (-174.832, 2.4, 1.86994),
        (57.492, d29, None),
        (-38.368, 6.669, 1.5168),  # 30
        (-38.785, 0.2, None),
        (152.24, 2.5, 1.713),
        (52.895, 2.3, None),
        (54.069, 9.0, 1.49782),
        (-72.922, 0.2, None),  # 35
        (80.42, 8.5, 1.49782),
        (-52.472, 2.5, 1.62041),
        (-319.412, 5.0, None),
        (INF, 69.0, 1.60881),
        (INF, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4765722A/embodiment-2")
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
print(json.dumps(out))
