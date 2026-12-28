"""US4537472A/embodiment-1: microscope objective, 13 elements, 1 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.8

ROWS = [  # radius, thickness, index
    (2.162, 1.259, 1.7495),  # 1
    (-3.806, 0.715, 1.81554),
    (1.265, 0.787, None),
    (-1.141, 1.431, 1.52682),
    (4.982, 1.538, 1.497),  # 5
    (-2.302, 0.036, None),
    (-3690.551, 0.422, 1.52682),
    (2.655, 2.504, 1.43389),
    (-2.65, 0.501, 1.6134),
    (-5.511, 0.043, None),  # 10
    (3.777, 2.396, 1.43389),
    (-3.772, 0.54, 1.65412),
    (2.834, 2.146, 1.6583),
    (-8.517, 0.036, None),
    (2.21, 1.073, 1.617),  # 15
    (4.049, 0.029, None),
    (1.222, 1.334, 1.883),
    (0.625, 0.211, 1.51633),
    (INF, 0.0465, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4537472A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
