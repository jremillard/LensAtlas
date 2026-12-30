"""Camera lens, 5 elements, 142.74 mm, f/5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.765e-07, -9.791e-10, -5.048e-13, 6.717e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.75, 10.45, 1.7725),  # 1
    (95.84, 2.53, None),
    (-163.49, 2.94, 1.69895),
    (30.22, 5.68, None),
    (137.11, 5.21, 1.8061),  # 5
    (-74.98, 3.53, None),
    (INF, 5.89, None),
    (-546.63, 6.54, 1.5927),
    (-38.36, 2.65, None),
    (-34.99, 3.53, 1.841),  # 10
    (-229.11, 85.81441, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770508A/example-6")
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
