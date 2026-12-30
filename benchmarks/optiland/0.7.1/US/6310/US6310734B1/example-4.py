"""Camera lens, 6 elements, 100 mm, f/6.3. Optiland 0.7.1.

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
    (25.49, 6.276, 1.65844),  # 1
    (69.586, 0.0, None),
    (69.586, 3.138, 1.59551),
    (18.002, 2.509, None),
    (24.527, 3.166, 1.63854),  # 5
    (36.4, 1.255, None),
    (-42.687, 3.14, 1.63854),
    (-27.37, 2.509, None),
    (-18.083, 2.261, 1.59551),
    (-177.366, 0.0, None),  # 10
    (-177.366, 5.659, 1.65844),
    (-23.211, 106.232731, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6310734B1/example-4")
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
