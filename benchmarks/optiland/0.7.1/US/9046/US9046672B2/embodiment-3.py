"""Miniature camera lens, 6 elements, 4.283 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0254, 0.0046, 0.00125, -0.0308),
    3: (0.0, -0.243, 0.114, -0.109, -0.00337),
    4: (0.0, -0.283, -0.0143, 0.00602, -0.0649),
    5: (0.0, -0.151, -0.201, 0.172, -0.049),
    6: (0.0, -0.0945, -0.182, 0.125, 0.0103),
    7: (0.0, -0.0647, -0.0926, 0.096, -0.0196),
    8: (0.0, 0.00871, 0.0602, 0.0296, -0.00356),
    9: (0.0, -0.121, 0.0785, -0.0144, -0.00128),
    10: (0.0, -0.103, -0.0149, -0.0208, 0.0115),
    11: (0.0, 0.112, -0.0826, 0.0117, 0.0037),
    12: (0.0, 0.0479, -0.0902, 0.0416, -0.00645),
    13: (0.0, -0.0836, 0.0105, -0.000427, -8.43e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.191, 0.43, 1.544),
    (2.819, 0.111, None),
    (2.199, 0.42, 1.544),
    (5.717, 0.156, None),  # 5
    (-12.83, 0.52, 1.544),
    (-2.07, 0.192, None),
    (-1.216, 0.467, 1.639),
    (-5.562, 0.212, None),
    (6.132, 0.677, 1.569),  # 10
    (-1.858, 0.736, None),
    (-2.869, 0.38, 1.507),
    (2.82, 0.3, None),
    (INF, 0.3, 1.516),
    (INF, 0.6, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9046672B2/embodiment-3")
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
