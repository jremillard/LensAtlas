"""Zoom lens, 8 elements, 112.28 to 117 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14
    1: (INF, 6.41, 16.78, 80.27151),
    2: (5944.46, 7.35, 15.83, 80.27151),
    3: (859.69, 13.45, 9.73, 80.27144),
}


def rows(d6, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (124.411, 6.2, 1.56907),  # 1
        (-171.269, 0.49, None),
        (43.807, 9.4, 1.56907),
        (-226.101, 0.39, None),
        (-171.986, 2.76, 1.62588),  # 5
        (83.847, d6, None),
        (-121.22, 4.2, 1.84666),
        (-51.459, 2.0, 1.58267),
        (37.967, d9, None),
        (-54.512, 1.5, 1.6727),  # 10
        (86.868, 6.44, 1.804),
        (-60.267, 0.2, None),
        (-798.973, 3.91, 1.804),
        (-96.484, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6532342B2/embodiment-2")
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
