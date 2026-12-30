"""Camera lens, 10 elements, 294 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d14, d19
    1: (INF, 3.882, 16.8091, 78.326929),
    2: (2423.9264, 14.7729, 5.9181, 78.327089),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (157.463, 12.2, 1.49782),  # 1
        (-1682.641, 0.1, None),
        (98.632, 19.3, 1.49782),
        (-387.044, 1.0, None),
        (-401.055, 4.6, 1.7495),  # 5
        (300.368, 39.6, None),
        (84.165, 3.1, 1.76684),
        (46.165, 12.5, 1.4645),
        (219.377, d9, None),
        (158.047, 8.4, 1.6727),  # 10
        (-91.089, 2.3, 1.50137),
        (62.149, 6.31, None),
        (-103.795, 2.3, 1.58267),
        (65.621, d14, None),
        (112.522, 8.2, 1.51823),  # 15
        (-64.444, 2.2, 1.77279),
        (-96.198, 35.0, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-6")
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
