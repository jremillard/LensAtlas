"""Camera lens, 9 elements, 392 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d14, d18
    1: (INF, 18.2409, 19.6667, 95.369932),
    2: (3198.9257, 31.2163, 6.6913, 95.369653),
}


def rows(d9, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (233.537, 11.8, 1.49782),  # 1
        (-744.832, 1.0, None),
        (132.172, 16.6, 1.49782),
        (-712.757, 2.5, None),
        (-622.601, 5.2, 1.7495),  # 5
        (380.065, 65.83, None),
        (130.032, 3.5, 1.7481),
        (67.822, 10.4, 1.49782),
        (495.828, d9, None),
        (-90000.0, 5.7, 1.6727),  # 10
        (-95.818, 2.5, 1.5168),
        (110.854, 3.85, None),
        (-216.517, 2.5, 1.56384),
        (81.169, d14, None),
        (154.427, 5.7, 1.49782),  # 15
        (-154.427, 56.5, None),
        (INF, 2.0, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-7")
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
