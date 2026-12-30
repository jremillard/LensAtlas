"""Telephoto lens, 7 elements, 97.932 to 100 mm, f/2.5. Optiland 0.7.1.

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
    1: (INF, 11.14, 24.61, 44.30095),
    2: (1042.6, 16.73, 19.02, 44.30116),
}


def rows(d7, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (93.52, 6.75, 1.6177),  # 1
        (-524.87, 0.15, None),
        (41.56, 3.59, 1.6176),
        (84.59, 0.25, None),
        (22.56, 5.7, 1.6779),  # 5
        (57.04, 1.51, 1.7006),
        (17.56, d7, None),
        (-368.71, 2.33, 1.8052),
        (-67.95, 1.04, 1.6779),
        (35.71, d10, None),  # 10
        (71.4, 5.5, 1.4952),
        (-65.45, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4610514A/embodiment-4")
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
