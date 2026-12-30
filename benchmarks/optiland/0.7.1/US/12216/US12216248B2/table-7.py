"""Miniature camera lens, 3 elements, 0.87 mm, f/2.244. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-34.9089, 0.17942, -0.20241, 0.15448, -0.079812, 0.027276, -0.0058813, 0.0007252, -3.914e-05),
    2: (-0.6628, 0.01123, -1.3452, 12.864, -60.44, 152.34, -215.46, 160.8, -49.184),
    3: (-1.4924, -0.35729, 1.8138, -7.7225, 21.908, -37.008, 33.322, -12.183, 0.0),
    4: (58.8315, 0.40262, -3.9331, 43.198, 178.98, -6424.3, 44720.0, -104750.0, 0.0),
    6: (2.8816, -0.36148, 8.5865, -85.693, 545.32, -2034.0, 4049.7, -3317.0, 0.0),
    7: (-0.8899, 0.1198, -0.21444, 2.002, -5.4811, 8.401, -4.0236, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.1652, 0.4104, 1.54),  # 1
    (0.6997, 0.3349, None),
    (0.971, 1.1171, 1.67),
    (5.9787, 0.1, None),
    (INF, 0.1322, None),  # 5
    (4.5456, 0.8734, 1.55),
    (-0.708, 0.1747, None),
    (INF, 0.21, 1.52),
    (INF, 1.0768, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12216248B2/table-7")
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
