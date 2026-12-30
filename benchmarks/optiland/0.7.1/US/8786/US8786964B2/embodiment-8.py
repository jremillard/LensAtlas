"""Miniature camera lens, 3 elements, 2.06 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.44223, -0.14804, 1.4145, -12.323, 28.868, -122.68, 0.0, 0.0),
    3: (-26.268, -0.8898, -5.9142, 35.046, -56.498, -186.18, 0.0, 0.0),
    4: (10.11, -1.5531, 4.1683, -15.265, 265.62, -888.22, 0.0, 0.0),
    5: (-1.0, -0.52522, 3.2099, 8.1121, 64.975, -148.15, 0.0, 0.0),
    6: (-1.0, -1.086, -3.0205, 21.885, -92.143, 191.58, -455.09, 648.47),
    7: (-4.9918, -0.4123, 0.1981, -0.15163, 0.025241, -0.049244, 0.032158, -0.0046092),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.071, None),  # 1
    (0.73, 0.352, 1.542),
    (3.299, 0.092, None),
    (-10.877, 0.2, 1.65),
    (INF, 0.369, None),  # 5
    (-26.455, 0.72, 1.544),
    (2.035, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.202, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-8")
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
