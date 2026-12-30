"""Zoom lens, 19 elements, 36 to 314.39 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d25, d28, d33
    1: (2.1, 40.3, 3.2, 30.6, 80.67021),
    2: (39.2, 22.9, 44.3, 7.0, 80.54255),
    3: (60.9, 3.1, 68.3, 2.8, 80.30016),
}


def rows(d5, d14, d25, d28, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (137.27, 3.53, 1.72047),  # 1
        (67.5, 12.06, 1.497),
        (-982.44, 0.09, None),
        (64.9, 8.82, 1.497),
        (350.65, d5, None),  # 5
        (82.19, 2.0, 1.883),
        (22.93, 6.5, None),
        (-101.0, 1.5, 1.883),
        (69.56, 1.8, None),
        (45.33, 4.0, 1.84666),  # 10
        (-175.0, 2.8, None),
        (-36.18, 1.5, 1.883),
        (89.43, 4.0, 1.84666),
        (-97.99, d14, None),
        (-618.02, 4.0, 1.53256),  # 15
        (-90.34, 0.1, None),
        (126.34, 4.0, 1.53256),
        (-441.99, 0.1, None),
        (71.98, 4.0, 1.49388),
        (607.37, 0.1, None),  # 20
        (42.15, 4.0, 1.51742),
        (423.06, 6.0, 1.84666),
        (40.13, 3.5, None),
        (208.89, 4.5, 1.755),
        (-125.85, d25, None),  # 25
        (-65.76, 5.22, 1.84666),
        (-30.58, 1.57, 1.883),
        (-1143.97, d28, None),
        (4597.59, 5.53, 1.816),
        (-65.08, 1.01, None),  # 30
        (116.34, 9.06, 1.49388),
        (-53.01, 2.21, 1.84666),
        (-188.91, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4896950A/example-18")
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
