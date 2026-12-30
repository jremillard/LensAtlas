"""Telephoto lens, 7 elements, 93.809 to 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10, d12
    1: (INF, 12.54, 25.12, 28.595),
    2: (1032.7, 19.23, 18.42, 28.60518),
}


def rows(d7, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (81.18, 7.38, 1.6073),  # 1
        (-10595.16, 0.15, None),
        (37.86, 4.81, 1.6073),
        (93.44, 0.15, None),
        (20.89, 6.0, 1.6689),  # 5
        (50.14, 1.55, 1.8052),
        (16.48, d7, None),
        (204.27, 1.28, 1.8052),
        (-83.35, 1.03, 1.6779),
        (31.35, d10, None),  # 10
        (44.09, 6.08, 1.5111),
        (819.02, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4610514A/embodiment-1")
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
