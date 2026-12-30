"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.042  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d12
    1: (14.27755, 0.7377, 0.213, -0.001957),
    2: (1.54198, 0.1694, 0.7813, -0.001545),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (1.9989, 0.1714, 1.51633),  # 1
        (0.348, 0.4689, None),
        (INF, 0.1389, None),
        (-1.2988, 0.3433, 1.6968),
        (-0.6881, d5, None),  # 5
        (52.6913, 0.5319, 1.6968),
        (-1.871, 0.2159, None),
        (2.3843, 0.9709, 1.713),
        (-0.8613, 0.4555, 1.78472),
        (1.8834, d10, None),  # 10
        (1.4427, 0.7476, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764001A/embodiment-4")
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
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
