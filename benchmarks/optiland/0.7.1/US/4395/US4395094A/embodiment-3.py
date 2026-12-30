"""Camera lens, 7 elements, 51.6 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13
    1: (INF, 16.121, 37.964068),
    2: (354.649, 17.894, 45.649426),
}


def rows(d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (45.529, 4.8, 1.744),  # 1
        (490.732, 0.1, None),
        (27.052, 5.9, 1.79631),
        (46.072, 1.3, None),
        (87.913, 1.6, 1.69895),  # 5
        (17.602, d6, None),
        (-17.356, 1.0, 1.72825),
        (-500.0, 7.0, 1.80411),
        (-26.968, 0.2, None),
        (-94.634, 4.4, 1.713),  # 10
        (-31.468, 0.1, None),
        (114.654, 2.5, 1.76684),
        (-260.047, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4395094A/embodiment-3")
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
