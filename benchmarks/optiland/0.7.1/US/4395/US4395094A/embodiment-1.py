"""Camera lens, 6 elements, 51.6 mm, f/1.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11
    1: (INF, 12.867, 37.347809),
    2: (286.916, 17.622, 47.327978),
}


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (45.9, 4.6, 1.80411),  # 1
        (353.259, 0.1, None),
        (21.215, 4.7, 1.713),
        (35.262, 1.4, None),
        (63.1, 1.1, 1.6727),  # 5
        (16.12, d6, None),
        (-16.588, 1.3, 1.74),
        (-100.0, 5.4, 1.76684),
        (-20.429, 0.1, None),
        (204.3, 3.45, 1.80411),  # 10
        (-54.861, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4395094A/embodiment-1")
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
