"""Wide-angle lens, 8 elements, 0.33 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.015  # no value depends on it

POSITIONS = {  # d15, d17
    1: (0.75, 0.05),
    2: (0.05, 0.75),
}


def rows(d15, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3.323, 0.45, 1.883),  # 1
        (0.915, 0.907, None),
        (81.761, 0.3, 1.883),
        (1.343, 0.301, None),
        (INF, 2.099, 1.883),  # 5
        (INF, 0.05, None),
        (3.471, 0.586, 1.7847),
        (-0.674, 0.858, 1.883),
        (-1.953, 0.05, None),
        (INF, 0.05, None),  # 10
        (2.358, 0.4, 1.9229),
        (0.571, 0.569, 1.5481),
        (-2.314, 0.1, None),
        (6.04, 0.6, 1.4387),
        (-0.891, d15, None),  # 15
        (-3.871, 0.4, 1.9229),
        (-2.786, d17, None),
        (INF, 0.3, 1.5163),
        (INF, 0.03, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11906712B2/example-9")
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
print(json.dumps(out))
