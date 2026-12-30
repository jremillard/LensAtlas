"""Miniature camera lens, 3 elements, 1.301 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (6.5487, -0.52641, -11.052, 10.11, 3387.4, -57513.0, 330020.0),
    4: (0.61435, 0.01964, -16.051, 198.42, -1453.9, 7989.3, -27785.0),
    5: (-1.2102, 1.042, -25.773, 369.52, -1332.8, -1764.0, 19603.0),
    6: (-0.479, 0.33289, 5.5854, 10.169, 16.981, -203.76, 143.79),
    7: (-6.295, 0.13469, -1.2621, 2.7533, -4.7837, 8.0219, -12.976),
    8: (-1.5064, -0.79997, 1.146, -1.1665, 0.51415, -0.62778, 0.74473),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 0.005, None),
    (1.484, 0.545, 1.535),
    (-0.708, 0.202, None),
    (-0.272, 0.255, 1.634),  # 5
    (-0.466, 0.028, None),
    (0.606, 0.25, 1.535),
    (0.8, 0.192, None),
    (INF, 0.145, 1.517),
    (INF, 0.13, None),  # 10
    (INF, 0.4, 1.517),
    (INF, 0.045, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9733452B2/example-4")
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
