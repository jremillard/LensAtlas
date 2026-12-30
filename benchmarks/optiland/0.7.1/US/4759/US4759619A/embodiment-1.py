"""Wide-angle lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d15
    1: (INF, 38.618, 151.303247),
    2: (997.867481, 27.573, 162.275133),
}


def rows(d4, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (452.582, 11.928, 1.7106),  # 1
        (1563.231, 0.487, None),
        (117.218, 4.472, 1.51112),
        (62.786, d4, None),
        (167.395, 4.743, 1.5168),  # 5
        (48.647, 32.52, None),
        (135.029, 39.838, 1.77551),
        (-356.346, 14.413, None),
        (687.824, 15.65, 1.741),
        (-153.659, 10.586, 1.80518),  # 10
        (148.539, 6.504, None),
        (-137.606, 8.13, 1.62135),
        (-74.121, 0.487, None),
        (875.879, 11.382, 1.6583),
        (-115.002, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4759619A/embodiment-1")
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
