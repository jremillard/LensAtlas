"""Telephoto lens, 7 elements, 90.115 to 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11, d13
    1: (INF, 13.58, 11.4, 41.24574),
    2: (912.4, 19.37, 5.61, 41.24513),
}


def rows(d8, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (37.69, 4.0, 1.5173),  # 1
        (-408.24, 0.15, None),
        (27.01, 5.0, 1.4952),
        (169.78, 1.06, None),
        (409.74, 1.79, 1.733),  # 5
        (47.41, 0.25, None),
        (18.45, 2.05, 1.6661),
        (14.98, d8, None),
        (-359.92, 2.3, 1.8052),
        (-38.89, 1.02, 1.6195),  # 10
        (26.98, d11, None),
        (84.12, 2.05, 1.5112),
        (-107.7, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4610514A/embodiment-6")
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
out["m_near"] = magnification(lens)
print(json.dumps(out))
