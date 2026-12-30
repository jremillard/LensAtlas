"""Zoom copying lens, 6 elements, 197.75 mm at 1 : 1, f/7. Optiland 0.7.1.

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
    1: (374.107, 3.0, 3.33, 373.3871),
    2: (456.729, 6.95, 7.73, 282.4201),
}


def rows(d2, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-85.925, 3.38, 1.62588),  # 1
        (-179.654, d2, None),
        (85.802, 7.59, 1.6935),
        (-94.993, 6.32, None),
        (-59.422, 3.0, 1.53256),  # 5
        (618.153, 6.0, None),
        (-618.153, 3.0, 1.53256),
        (59.422, 6.32, None),
        (94.993, 7.59, 1.6935),
        (-85.802, d10, None),  # 10
        (179.654, 3.38, 1.62588),
        (85.925, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4813773A/example-1")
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
