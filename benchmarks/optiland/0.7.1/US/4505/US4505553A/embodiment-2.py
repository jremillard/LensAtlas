"""US4505553A/embodiment-2: microscope objective, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.125022

ROWS = [  # radius, thickness, index
    (-2.3622, 0.4837, 1.762),  # 1
    (2.1018, 1.1751, 1.84666),
    (-19.0479, 1.5667, None),
    (44.0658, 0.47, 1.6968),
    (2.778, 2.701, 1.43389),  # 5
    (-2.7783, 0.5288, 1.6134),
    (-5.2938, 0.0588, None),
    (8.7579, 1.4576, 1.43389),
    (-8.7564, 0.0588, None),
    (4.7338, 2.3913, 1.43389),  # 10
    (-5.0227, 0.8965, 1.65412),
    (2.9515, 2.1552, 1.617),
    (-7.684, 0.0588, None),
    (2.5702, 1.1507, 1.497),
    (4.5203, 0.0459, None),  # 15
    (1.0734, 1.2473, 1.60311),
    (0.8353, 0.3381, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4505553A/embodiment-2")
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
