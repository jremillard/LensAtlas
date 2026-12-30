"""Camera lens, 7 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d13
    1: (INF, 2.0, 28.4, 38.201468),
    2: (2475.4, 1.9142, 24.1964, 42.490868),
    3: (739.18, 1.0876, 16.2781, 51.235668),
}


def rows(d2, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (44.8766, 12.1831, 1.64),  # 1
        (462.1476, d2, None),
        (34.9322, 7.3, 1.84042),
        (66.8348, 2.2, None),
        (160.2959, 2.4, 1.74),  # 5
        (22.8649, d6, None),
        (-27.7635, 1.8, 1.7495),
        (-406.9941, 0.3, None),
        (-182.516, 8.8635, 1.84042),
        (-27.4839, 2.0, 1.65128),  # 10
        (-39.2876, 0.2, None),
        (76.3344, 4.9693, 1.6968),
        (-139.8431, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627686A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
