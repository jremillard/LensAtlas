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
    1: (INF, 13.623, 38.221056),
    2: (364.224, 16.577, 45.766151),
}


def rows(d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (59.5, 4.5, 1.77279),  # 1
        (4804.893, 0.15, None),
        (25.448, 5.0, 1.80411),
        (43.781, 1.8, None),
        (78.162, 1.8, 1.64831),  # 5
        (17.822, d6, None),
        (-17.711, 1.65, 1.7552),
        (-200.0, 6.15, 1.78797),
        (-26.332, 0.15, None),
        (-135.239, 4.6, 1.77279),  # 10
        (-33.578, 0.2, None),
        (124.264, 2.15, 1.80411),
        (-82604.571, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4395094A/embodiment-2")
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
