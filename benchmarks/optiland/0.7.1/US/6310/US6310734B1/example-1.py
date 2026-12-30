"""Camera lens, 6 elements, 100 mm, f/6. Optiland 0.7.1.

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
    (27.667, 8.15, 1.65844),  # 1
    (2173.443, 0.0, None),
    (2173.443, 2.857, 1.59551),
    (23.555, 2.178, None),
    (71.136, 4.707, 1.63854),  # 5
    (229.063, 8.431, None),
    (-33.162, 5.222, 1.63854),
    (-22.556, 1.827, None),
    (-16.855, 2.763, 1.59551),
    (-180.225, 0.0, None),  # 10
    (-180.225, 7.845, 1.65844),
    (-25.101, 97.093851, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6310734B1/example-1")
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
