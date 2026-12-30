"""Miniature camera lens, 3 elements, 1.16 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.5816, -0.93307, 0.22485, -21.919, 0.0, 0.0, 0.0),
    2: (-89.231, -3.367, -0.027292, 142.95, 0.0, 0.0, 0.0),
    4: (-2.5357, -5.9941, -11.447, -411.17, 18241.0, -94560.0, 0.0),
    5: (-3.6715, -10.995, 104.33, -1155.6, 9016.6, -22990.0, 0.0),
    6: (-2.1994, -3.7022, 18.609, -55.221, 91.726, -78.819, 27.336),
    7: (-7.2018, -1.2793, 3.6037, -5.4395, 1.5935, 3.2563, -2.2184),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.371, 0.313, 1.544),  # 1
    (-1.589, -0.015, None),
    (INF, 0.297, None),
    (-0.292, 0.189, 1.544),
    (-0.298, 0.025, None),  # 5
    (0.655, 0.239, 1.544),
    (0.49, 0.25, None),
    (INF, 0.21, 1.517),
    (INF, 0.267, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146378B2/example-6")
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
