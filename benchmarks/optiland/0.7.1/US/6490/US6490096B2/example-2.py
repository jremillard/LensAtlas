"""Zoom lens, 22 elements, 8.002 to 128.032 mm, f/1.82 to 2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 23
EPD = 0.4  # no value depends on it

POSITIONS = {  # d10, d19, d22, d43
    1: (0.92, 50.24, 3.964, 0.04378682),
    2: (49.541, 3.943, 1.64, 0.04685732),
}


def rows(d10, d19, d22, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (-215.586, 2.25, 1.81264),  # 1
        (127.078, 3.57, None),
        (213.994, 9.43, 1.43496),
        (-145.576, 0.12, None),
        (173.914, 7.23, 1.43496),  # 5
        (-318.759, 7.87, None),
        (93.933, 9.21, 1.62032),
        (-462.817, 0.12, None),
        (64.732, 4.81, 1.88814),
        (115.846, d10, None),  # 10
        (106.468, 0.85, 1.88814),
        (13.262, 3.874, None),
        (62.563, 0.8, 1.88814),
        (29.323, 3.097, None),
        (-41.139, 2.28, 1.81643),  # 15
        (-21.09, 1.0, 1.82016),
        (247.926, 0.12, None),
        (33.702, 2.73, 1.85501),
        (INF, d19, None),
        (-28.173, 0.8, 1.8081),  # 20
        (36.233, 2.84, 1.85501),
        (-351.466, d22, None),
        (INF, 1.82, None),
        (INF, 5.02, 1.58565),
        (-29.692, 0.15, None),  # 25
        (159.31, 3.39, 1.59143),
        (-2167.1, 0.12, None),
        (114.237, 6.95, 1.51872),
        (-25.841, 1.25, 1.83931),
        (-68.431, 34.9, None),  # 30
        (46.985, 6.39, 1.51872),
        (-39.828, 0.12, None),
        (-1128.211, 4.84, 1.48914),
        (-26.754, 1.3, 1.83945),
        (27.903, 1.25, None),  # 35
        (33.776, 8.71, 1.48914),
        (-17.787, 1.25, 1.83945),
        (-39.983, 0.12, None),
        (85.513, 5.42, 1.52033),
        (-30.988, 10.331, None),  # 40
        (INF, 33.0, 1.6117),
        (INF, 13.2, 1.51825),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6490096B2/example-2")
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
print(json.dumps(out))
