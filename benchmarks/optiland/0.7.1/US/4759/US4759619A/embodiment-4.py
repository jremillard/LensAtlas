"""Wide-angle lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (INF, 36.098, 182.388497),
    2: (988.993192, 24.361, 194.064873),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (392.924, 18.59, 1.618),  # 1
        (982.308, 0.585, None),
        (119.36, 8.22, 1.6968),
        (66.364, d4, None),
        (160.037, 6.029, 1.6968),  # 5
        (58.671, 24.39, None),
        (360.852, 28.327, 1.70055),
        (-414.858, 5.478, None),
        (146.388, 4.878, 1.7725),
        (60.568, 10.21, None),  # 10
        (84.759, 35.429, 1.62012),
        (-145.13, 13.302, None),
        (300.042, 8.098, 1.80518),
        (111.728, 10.732, None),
        (-135.383, 13.659, 1.6),  # 15
        (-65.542, 0.585, None),
        (678.366, 5.024, 1.80518),
        (168.536, 19.512, 1.6),
        (-191.708, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4759619A/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
