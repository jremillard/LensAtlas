"""Camera lens, 8 elements, 100 mm, f/2.83. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d12, d16
    1: (INF, 5.4, 24.0, 41.023199),
    2: (269.8, 17.98, 14.38, 75.069312),
    3: (171.4, 28.32, 1.08, 112.829312),
}


def rows(d8, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-1117.28, 3.2, 1.5168),  # 1
        (-123.05, 0.15, None),
        (39.07, 5.0, 1.691),
        (142.066, 0.15, None),
        (26.741, 5.5, 1.691),  # 5
        (74.864, 0.32, None),
        (93.234, 2.5, 1.74),
        (20.311, d8, None),
        (175.874, 2.5, 1.6968),
        (52.297, 7.9, None),  # 10
        (-26.024, 3.5, 1.834),
        (-26.633, d12, None),
        (-25.989, 3.5, 1.80741),
        (-31.51, 0.15, None),
        (105.131, 4.0, 1.5168),  # 15
        (-90.768, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764000A/embodiment-7")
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
