"""Zoom lens, 11 elements, 39.7 to 101 mm, f/4.66 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.799, 18.09, 10.043827),
    2: (10.836, 9.229, 29.480866),
    3: (15.815, 2.637, 59.505721),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (349.6939, 1.5, 1.834),  # 1
        (32.8369, 1.1, None),
        (41.7711, 3.48, 1.617),
        (298.9985, 0.2, None),
        (28.346, 5.2, 1.51633),  # 5
        (-98.2782, d6, None),
        (-33.2301, 1.3, 1.7725),
        (21.722, 0.8, None),
        (27.4664, 2.51, 1.80518),
        (-442.8216, 9.8233, None),  # 10
        (INF, 1.9126, None),
        (-145.0362, 2.8, 1.62004),
        (-30.168, 0.1, None),
        (25.4422, 4.0, 1.58904),
        (-26.8413, 1.15, None),  # 15
        (-20.2236, 1.62, 1.74),
        (28.1734, 2.362, None),
        (56.8798, 3.29, 1.56873),
        (-20.1313, d19, None),
        (-32.6159, 3.297, 1.78472),  # 20
        (-18.0559, 1.5068, None),
        (-17.1348, 1.6, 1.7725),
        (125.4215, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4773744A/embodiment-1")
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
