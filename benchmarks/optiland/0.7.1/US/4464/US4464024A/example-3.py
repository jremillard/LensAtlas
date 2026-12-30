"""Wide-angle lens of a microfilm reader for an image rotating prism, f/3.8, 23 times, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.44556, 0.0623, 1.64769),  # 1
    (-2.12113, 0.0315, None),
    (-0.69222, 0.0361, 1.74077),
    (0.52463, 0.0679, None),
    (-0.88101, 0.1638, 1.7859),  # 5
    (-0.48693, 0.0052, None),
    (1.27673, 0.1883, 1.7725),
    (-0.4693, 0.0497, 1.6668),
    (-7.41892, 0.2054, None),
    (2.13087, 0.0497, 1.53996),  # 10
    (0.67938, 0.52806, None),
    (INF, 0.1162, 1.51633),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464024A/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
