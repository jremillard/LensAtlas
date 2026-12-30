"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.094e-05, 1.2483e-07, -1.9506e-09, 9.7455e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.829, 1.49, 1.7725),  # 1
    (14.335, 4.91, None),
    (-112.034, 1.29, 1.51633),
    (21.403, 2.16, None),
    (155.159, 4.49, 1.84666),  # 5
    (-24.296, 0.1, None),
    (13.937, 3.74, 1.84666),
    (8.225, 17.52, None),
    (-75.16, 6.36, 1.7725),
    (-18.342, 0.1, None),  # 10
    (52.875, 1.49, 1.84666),
    (12.314, 9.11, 1.7725),
    (-78.843, 0.1, None),
    (14.223, 6.36, 1.6691),
    (76.838, 4.94, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, 0.004179783, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513045A/table-1")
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
