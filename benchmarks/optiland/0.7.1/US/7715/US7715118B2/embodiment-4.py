"""Camera lens, 9 elements, 34.43 mm, f/2.88. Optiland 0.7.1.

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

POSITIONS = {  # d13, d17
    1: (1.0, 37.007525),
    2: (13.31, 37.007123),
    3: (25.63, 37.009228),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (29.104, 2.9, 1.80518),  # 1
        (46.173, 0.26, None),
        (26.891, 1.6, 1.744),
        (11.58, 13.56, None),
        (45.822, 5.27, 1.7725),  # 5
        (-14.791, 1.3, 1.54814),
        (295.333, 8.33, None),
        (-25.168, 1.2, 1.74077),
        (52.842, 1.43, None),
        (-61.557, 2.82, 1.6516),  # 10
        (-20.881, 0.21, None),
        (51.98, 3.35, 1.741),
        (-37.779, d13, None),
        (232.315, 1.39, 1.7725),
        (34.13, 0.72, None),  # 15
        (53.207, 2.58, 1.54814),
        (-122.135, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715118B2/embodiment-4")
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
