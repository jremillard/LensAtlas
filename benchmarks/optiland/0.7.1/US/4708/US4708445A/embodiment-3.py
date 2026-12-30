"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d8, d16
    1: (INF, 0.0031, 0.2045, 0.762677),
    2: (10.491007, 0.026, 0.2061, 0.860751),
    3: (2.381346, 0.154, 0.2045, 1.277186),
}


def rows(d4, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (1.1032, 0.0393, 1.68893),  # 1
        (0.7024, 0.0448, None),
        (3.2065, 0.063, 1.713),
        (-1.6032, d4, None),
        (0.428, 0.1259, 1.7725),  # 5
        (0.9913, 0.0276, None),
        (-20.4265, 0.0228, 1.58144),
        (0.3847, d8, None),
        (-0.453, 0.0214, 1.6825),
        (1.756, 0.1066, 1.72),  # 10
        (-0.6318, 0.0019, None),
        (-1.2667, 0.0437, 1.7725),
        (-0.6228, 0.0019, None),
        (2.912, 0.0763, 1.7725),
        (-0.5707, 0.0253, 1.7552),  # 15
        (-3.3913, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708445A/embodiment-3")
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
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
