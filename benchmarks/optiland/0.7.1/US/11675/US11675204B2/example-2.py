"""Camera lens for an endoscope with a color-separating prism, 5 elements, 16.62 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.82  # no value depends on it

POSITIONS = {  # d10, d12
    1: (2.944, 3.145),
    2: (2.354, 3.735),
    3: (1.504, 4.585),
}


def rows(d10, d12):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.7, 1.7682),  # 1
        (INF, 0.0, None),
        (INF, 0.78, None),
        (12.383, 1.651, 1.91048),
        (-25.539, 1.0, None),  # 5
        (-12.209, 0.7, 1.60718),
        (8.899, 1.798, None),
        (-9.308, 2.6, 1.85505),
        (24.399, 2.6, 1.77621),
        (-9.542, d10, None),  # 10
        (22.092, 1.789, 1.77621),
        (-49.937, d12, None),
        (INF, 1.09, 1.515),
        (INF, 0.7, None),
        (INF, 12.0, 1.60718),  # 15
        (INF, 0.93, None),
        (INF, 0.7, 1.51872),
        (INF, 0.5, 1.51872),
        (INF, 0.4, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11675204B2/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
