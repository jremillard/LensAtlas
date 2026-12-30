"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d17
    1: (INF, 0.0019, 0.818573),
    2: (2.38057, 0.11, 1.323535),
}


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (0.9538, 0.0393, 1.68893),  # 1
        (0.6422, 0.0447, None),
        (7.2925, 0.063, 1.713),
        (-1.4902, d4, None),
        (0.4926, 0.1262, 1.7725),  # 5
        (1.004, 0.0276, None),
        (-14.2218, 0.022, 1.58144),
        (0.579, 0.2027, None),
        (-0.344, 0.0214, 1.6825),
        (-0.7648, 0.1066, 1.72),  # 10
        (-0.4948, 0.0019, None),
        (-0.8132, 0.0441, 1.7725),
        (-0.4937, 0.0019, None),
        (2.0835, 0.0778, 1.7725),
        (-0.6346, 0.0097, None),  # 15
        (-0.5772, 0.0253, 1.7552),
        (-3.3894, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708445A/embodiment-5")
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
