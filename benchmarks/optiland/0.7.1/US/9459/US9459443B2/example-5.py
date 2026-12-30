"""Endoscope objective, 8 elements, 1 to 0.984 mm, f/3.735 to 3.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.049  # no value depends on it

POSITIONS = {  # d9, d11
    1: (1.48113, 0.28799),
    2: (0.63434, 1.13479),
}


def rows(d9, d11):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.6019, 1.883),  # 1
        (1.7554, 0.697, None),
        (INF, 0.0451, None),
        (INF, 0.9029, 1.518),
        (INF, 0.2599, None),  # 5
        (-4.5983, 0.4843, 1.883),
        (5.2759, 0.154, None),
        (3.2577, 2.1439, 1.92286),
        (-45.0144, d9, None),
        (-1.3809, 0.6003, 1.6516),  # 10
        (-1.8282, d11, None),
        (INF, 0.0451, None),
        (4.9232, 0.9551, 1.48749),
        (-1.7032, 0.3762, 1.883),
        (-2.5955, 0.0301, None),  # 15
        (INF, 0.0451, None),
        (11.1469, 0.9767, 1.48749),
        (-1.7938, 0.4514, 2.0033),
        (-2.8063, 0.7162, None),
        (INF, 0.0451, None),  # 20
        (INF, 0.0497, 1.53),
        (INF, 5.4293, 1.72916),
        (INF, 0.015, 1.51),
        (INF, 0.7524, 1.61062),
        (INF, 0.301, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-5")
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
print(json.dumps(out))
