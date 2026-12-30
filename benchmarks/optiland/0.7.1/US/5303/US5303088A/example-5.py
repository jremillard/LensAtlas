"""Camera lens, 7 elements, 92.83 mm, f/4.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (77.525, 6.67, 1.68893),  # 1
    (274.798, 0.2, None),
    (87.114, 3.0, 1.51633),
    (28.232, 17.64, None),
    (78.913, 2.5, 1.6968),  # 5
    (36.969, 31.22, None),
    (51.694, 7.0, 1.51742),
    (89.91, 21.21, None),
    (-88.376, 2.0, 1.834),
    (79.869, 11.64, 1.51633),  # 10
    (-46.578, 0.2, None),
    (174.548, 9.92, 1.51633),
    (-68.838, 183.980245, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303088A/example-5")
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
