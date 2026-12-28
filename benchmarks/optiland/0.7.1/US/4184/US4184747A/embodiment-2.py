"""US4184747A/embodiment-2: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.3126, 0.2486, 1.61484),  # 1
    (4.6592, 1.0278, 1.72),
    (-2.2353, 4.2798, None),
    (5.4291, 0.6823, 1.4925),
    (-2.4781, 0.2415, 1.8074),  # 5
    (-11.9166, 0.0373, None),
    (2.1959, 0.8817, 1.43389),
    (-2.1418, 0.2369, 1.57501),
    (-225.0088, 0.0263, None),
    (1.5078, 0.4025, 1.4925),  # 10
    (7.9397, 0.0258, None),
    (1.0928, 1.1273, 1.804),
    (0.6174, 0.1775, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-2")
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
