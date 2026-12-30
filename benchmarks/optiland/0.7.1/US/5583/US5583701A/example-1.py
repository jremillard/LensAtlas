"""Zoom lens, 16 elements, 36.15 to 76.398 mm, f/2.85. Optiland 0.7.1.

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

POSITIONS = {  # d5, d15, d22, d28, d32
    1: (1.747, 10.299, 12.254, 1.85, 44.015538),
    2: (8.448, 5.154, 5.737, 16.227, 44.01529),
    3: (14.911, 1.25, 1.5, 26.105, 44.014623),
}


def rows(d5, d15, d22, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (238.1975, 2.0, 1.80518),  # 1
        (66.0466, 8.2467, 1.691),
        (-185.9223, 0.15, None),
        (33.9942, 5.723, 1.497),
        (77.0448, d5, None),  # 5
        (68.9446, 1.6, 1.83481),
        (19.8819, 5.1446, None),
        (-64.8939, 1.5, 1.81554),
        (31.0382, 0.15, None),
        (30.739, 4.25, 1.84666),  # 10
        (-94.1455, 1.6051, None),
        (-29.7254, 1.5, 1.7859),
        (-4728.2119, 0.15, None),
        (106.6638, 2.15, 1.80518),
        (-510.218, d15, None),  # 15
        (INF, 1.285, None),
        (153.138, 3.4, 1.83481),
        (-61.6556, 0.15, None),
        (71.8428, 3.6, 1.6968),
        (-119.973, 2.5624, None),  # 20
        (-36.5138, 1.7, 1.7552),
        (-480.4445, d22, None),
        (52.9777, 4.55, 1.834),
        (-103.6222, 0.15, None),
        (-255.4441, 2.8583, 1.7847),  # 25
        (37.8814, 2.7179, None),
        (816.2273, 3.55, 1.7725),
        (-54.254, d28, None),
        (141.8157, 5.3066, 1.6968),
        (-55.5986, 1.8985, None),  # 30
        (-39.4601, 2.5, 1.80518),
        (-79.2834, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583701A/example-1")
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
print(json.dumps(out))
