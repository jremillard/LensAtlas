"""Miniature camera lens, 5 elements, 4.554 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.0465, 0.0048, 0.0225, -0.0455, 0.0482, -0.0221, 0.0),
    4: (0.0, -0.0176, 0.0589, -0.0373, 0.0397, -0.0072, 0.0),
    5: (0.2717, -0.0163, 0.0845, -0.0306, 0.0053, 0.0516, 0.0),
    6: (0.0, -0.1059, -0.0144, -0.0159, 0.0041, 0.0313, 0.0),
    7: (0.0, -0.0317, -0.0741, 0.0298, 0.0012, 0.0047, 0.0),
    8: (-19.0591, -0.0482, 0.0024, -0.0227, 0.0103, 0.0004, 0.0036),
    9: (-0.4489, -0.0087, 0.002, 0.0113, -0.0043, -0.0001, 0.0004),
    10: (-44.0324, -0.1042, 0.0255, -0.0008, -0.0002, 0.0, 0.0),
    11: (-4.5982, -0.0466, 0.0132, -0.0027, 0.0003, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3257, None),  # 1
    (1.5994, 0.6707, 1.5465),
    (INF, 0.08, None),
    (-26.4725, 0.22, 1.6483),
    (4.2325, 0.4495, None),  # 5
    (-34.1499, 0.5468, 1.5465),
    (-6.8385, 0.2813, None),
    (-2.4986, 0.4846, 1.5465),
    (-2.6945, 0.3507, None),
    (5.1061, 1.3677, 1.534),  # 10
    (2.1012, 0.3, None),
    (INF, 0.21, 1.5297),
    (INF, 0.4691, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9612422B2/embodiment-1")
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
