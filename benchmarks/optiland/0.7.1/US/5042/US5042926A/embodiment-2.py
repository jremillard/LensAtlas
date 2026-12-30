"""Zoom lens, 11 elements, 30.943 to 101.998 mm, f/2.98 to 7.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (20.079, 12.344, 2.570705),
    2: (13.51, 12.719, 4.156674),
    3: (7.089, 5.044, 26.77421),
    4: (0.51, 1.349, 57.835717),
}


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-62.707, 1.6, 1.6968),  # 1
        (23.134, 1.2, None),
        (24.394, 3.4, 1.64769),
        (183.184, d4, None),
        (24.14, 3.0, 1.713),  # 5
        (-50.0, 1.2, 1.84666),
        (-132.466, 1.7, None),
        (17.138, 2.2, 1.58913),
        (66.643, 0.9, None),
        (-62.259, 4.5, 1.834),  # 10
        (15.206, 1.1, None),
        (25.6, 3.0, 1.58913),
        (-25.67, d13, None),
        (-55.581, 4.0, 1.62004),
        (-17.752, 1.5, None),  # 15
        (-18.748, 1.6, 1.713),
        (-87.503, 4.6, None),
        (-15.624, 1.4, 1.7725),
        (-62.392, 3.0, 1.72825),
        (-30.602, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5042926A/embodiment-2")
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
