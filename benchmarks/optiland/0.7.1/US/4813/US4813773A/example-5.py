"""Zoom copying lens, 6 elements, 198.48 mm at 1 : 1, f/7. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d10, d12
    1: (378.479, 3.0, 3.33, 379.8458),
    2: (448.364, 19.91, 22.12, 274.2631),
}


def rows(d2, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-160.087, 2.5, 1.80518),  # 1
        (-212.768, d2, None),
        (59.136, 6.23, 1.734),
        (-123.386, 2.9, None),
        (-74.793, 2.0, 1.6393),  # 5
        (84.084, 8.25, None),
        (-93.147, 2.0, 1.6393),
        (78.517, 2.9, None),
        (124.973, 6.23, 1.734),
        (-59.12, d10, None),  # 10
        (212.768, 2.5, 1.80518),
        (160.087, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4813773A/example-5")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
