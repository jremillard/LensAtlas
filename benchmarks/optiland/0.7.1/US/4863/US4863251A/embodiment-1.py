"""Document scanner lens of the double Gauss type, 50 mm, F/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (29.863, 2.67, 1.713),  # 1
    (75.6383, 0.7584, None),
    (11.756, 2.68, 1.691),
    (20.8345, 1.71, 1.69895),
    (9.5827, 5.1627, None),  # 5
    (INF, 8.8292, None),
    (-11.0582, 1.31, 1.56138),
    (99.1725, 3.9641, 1.58913),
    (-16.0504, 0.2547, None),
    (-229.5088, 2.4985, 1.6935),  # 10
    (-31.7189, 34.894, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863251A/embodiment-1")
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
