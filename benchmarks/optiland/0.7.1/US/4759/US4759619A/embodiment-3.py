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

POSITIONS = {  # object distance, d4, d16
    1: (INF, 46.748, 150.395637),
    2: (974.118002, 36.073, 160.789636),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (236.172, 12.602, 1.713),  # 1
        (491.236, 0.487, None),
        (108.239, 4.472, 1.51112),
        (63.712, d4, None),
        (211.394, 4.473, 1.5168),  # 5
        (45.182, 24.39, None),
        (177.731, 41.87, 1.77551),
        (-379.485, 14.413, None),
        (680.549, 8.25, 1.741),
        (-138.38, 7.962, None),  # 10
        (-136.141, 10.586, 1.80518),
        (193.959, 6.504, None),
        (-126.253, 8.13, 1.62135),
        (-68.525, 0.487, None),
        (2278.007, 12.195, 1.6405),  # 15
        (-97.515, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4759619A/embodiment-3")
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
