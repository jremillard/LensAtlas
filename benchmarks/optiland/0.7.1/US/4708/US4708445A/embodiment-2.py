"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d15
    1: (INF, 0.0031, 0.75465),
    2: (2.403588, 0.151, 1.258058),
}


def rows(d4, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (1.1356, 0.0396, 1.68893),  # 1
        (0.7265, 0.0451, None),
        (3.1457, 0.0636, 1.713),
        (-1.6344, d4, None),
        (0.4659, 0.1467, 1.7725),  # 5
        (1.0347, 0.0275, None),
        (-5.9928, 0.0235, 1.58921),
        (0.4357, 0.2013, None),
        (-0.4482, 0.1291, 1.71285),
        (-0.6286, 0.002, None),  # 10
        (-1.5158, 0.045, 1.72),
        (-0.5875, 0.002, None),
        (1.8771, 0.0817, 1.72916),
        (-0.6521, 0.0255, 1.7552),
        (-4.8988, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708445A/embodiment-2")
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
print(json.dumps(out))
