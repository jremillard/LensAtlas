"""Miniature camera lens, 4 elements, 4.86 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.01449298, 0.01843795, -0.01105796, 0.00186031, -0.00245144, -0.00046593, -0.00034403),
    2: (-1147.538435, -0.06283036, -0.01765873, 0.01550469, -0.00405598, -0.00060426, 0.0),
    3: (3.14844805, -0.06897041, 0.01039228, -0.03498819, 0.05620625, -0.02628939, 0.0041258),
    4: (-0.4407084, 0.00157574, 0.00543905, -0.00910431, 0.00611069, 0.0072802, -0.00344276),
    5: (12.09442763, 0.06095991, -0.01939214, 0.01420609, -0.00576103, 0.00030948, 0.00023678),
    6: (-5.15217881, -0.02285392, 0.01946222, 0.00171757, -0.00140762, -2.669e-05, 2.854e-05),
    7: (89.41103384, -0.0750778, 0.00774836, 0.00418726, -0.00154118, 0.00019432, -6.41e-06),
    8: (-7.14609635, -0.05186921, 0.01331282, -0.00322927, 0.00041286, -2.153e-05, -6.9e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.12245, 0.93396, 1.5199),  # 1
    (36.06678, 0.16854, None),
    (5.79982, 0.52564, 1.65055),
    (3.04856, 0.82517, None),
    (-5.56787, 0.8, 1.54413),  # 5
    (-1.48105, 0.09316, None),
    (23.66683, 0.8, 1.53438),
    (1.55398, 1.1342, None),
    (INF, 0.15, 1.45844),
    (INF, 0.3, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9207365B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
