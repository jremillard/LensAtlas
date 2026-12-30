"""Dot projector lens, 4 lenses, 4.49 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0414, 0.5919, -0.95682, 1.5246, 1.4408, -1.8549, 0.0, 0.0),
    2: (0.0, 0.67315, 5.7754, -61.253, 410.49, -1285.2, 1810.7, -945.51),
    3: (0.0, -0.06143, -14.837, 560.8, -12459.0, 146140.0, -899120.0, 2247000.0),
    4: (-27.1896, 1.7728, -7.6106, 90.3, -1097.0, 8771.2, -38775.0, 71022.0),
    5: (-60.0, -0.35555, 0.80956, 8.4511, -76.33, 307.21, -594.16, 447.87),
    6: (4.2188, 0.14957, -0.07123, 2.7423, -12.48, 34.176, -47.353, 28.473),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8791, 0.5585, 1.6337),  # 1
    (2.5988, 0.7737, None),
    (-0.6775, 0.28, 1.6337),
    (1.3727, 0.3675, None),
    (-2.6756, 0.2919, 1.616),  # 5
    (-1.7849, 0.05, None),
    (-2.2406, 0.5082, 1.82),
    (-1.0173, -0.3912, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-4")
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
