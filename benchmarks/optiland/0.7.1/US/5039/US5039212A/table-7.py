"""Zoom copying lens, 6 single lenses, 200 mm at 1 : 1, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d4, d6, d7, d9, d11, d13
    1: (303.748, 1.252, 13.968, 1.784, 1.784, 13.968, 1.252, 440.8251),
    2: (374.798, 0.5, 13.688, 0.3, 0.3, 13.688, 0.5, 374.798),
    3: (440.908, 1.252, 13.968, 1.784, 1.784, 13.968, 1.252, 303.7065),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-57.784, 3.0, 1.56732),  # 1
        (-690.953, d2, None),
        (215.372, 8.966, 1.72),
        (-68.469, d4, None),
        (-46.904, 7.713, 1.76182),  # 5
        (-60.797, d6, None),
        (INF, d7, None),
        (60.797, 7.713, 1.76182),
        (46.904, d9, None),
        (68.469, 8.966, 1.72),  # 10
        (-215.372, d11, None),
        (690.953, 3.0, 1.56732),
        (57.784, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5039212A/table-7")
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
