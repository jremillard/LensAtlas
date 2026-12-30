"""Camera lens, 9 elements, 100 mm, f/3.6. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (562.493, 13.055, 1.51633),  # 1
    (4109.489, 0.556, None),
    (117.132, 6.944, 1.834),
    (59.721, 12.639, None),
    (105.499, 6.111, 1.6968),  # 5
    (51.399, 14.389, None),
    (181.228, 5.555, 1.6968),
    (59.444, 12.278, None),
    (158.331, 32.777, 1.68893),
    (-315.879, 0.833, None),  # 10
    (136.493, 43.0, 1.51633),
    (-77.146, 30.417, None),
    (1333.316, 15.278, 1.713),
    (-42.833, 4.167, 1.834),
    (129.104, 2.361, None),  # 15
    (1291.239, 9.5, 1.713),
    (-78.777, 167.923369, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4660940A/example-7")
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
