"""Miniature camera lens, 3 elements, 4.73 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.59811284, -0.00063877031, 0.0060714497, -0.0043697258, -0.0012439563),
    2: (1.3643114, -0.02410266, -0.0044416453, 0.016103239, -0.038091394),
    4: (0.2993511, 0.0020284143, -0.18728982, 0.053630465, -0.070586498),
    5: (-0.35779826, -0.0075436027, -0.013983007, -0.0056716493, 0.006578425),
    6: (-2.200152, -0.14629082, 0.036773375, -0.0035191642, 0.00010151373),
    7: (-6.7404663, -0.076611749, 0.013750076, -0.001961736, 0.00010401028),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.925, 0.863, 1.6691),  # 1
    (5.863, 0.215, None),
    (INF, 0.867, None),
    (-1.757, 0.902, 1.5834),
    (-1.99, 0.24, None),  # 5
    (3.093, 0.758, 1.51742),
    (1.856, 0.75, None),
    (INF, 0.5, 1.5168),
    (INF, 0.353463, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646553B2/example-3")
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
