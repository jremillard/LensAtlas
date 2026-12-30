"""Camera lens, 16 elements, 14.36 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.26783e-06, -4.81914e-10, -2.29564e-12, 6.89174e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.774, 3.31, 1.7725),  # 1
    (27.504, 9.72, None),
    (65.547, 6.85, 1.6935),
    (66.29, 0.15, None),
    (36.851, 2.0, 1.7725),  # 5
    (15.83, 8.23, None),
    (67.88, 1.8, 1.7725),
    (17.48, 8.5, None),
    (48.015, 2.5, 1.7725),
    (15.619, 8.0, 1.78472),  # 10
    (-173.302, 2.51, None),
    (84.734, 8.0, 1.48749),
    (-12.822, 1.2, 1.84666),
    (-17.27, 3.78, None),
    (-24.481, 1.5, 1.883),  # 15
    (-37.533, 1.0, None),
    (INF, 1.03, None),
    (35.425, 9.0, 1.48749),
    (-20.0, 1.5, 1.883),
    (56.19, 0.78, None),  # 20
    (-150.273, 1.2, 1.84666),
    (29.831, 5.32, 1.48749),
    (-20.221, 0.15, None),
    (79.247, 2.0, 1.69591),
    (-306.35, 0.2, 1.5825),  # 25
    (104.129, 6.23, 1.6779),
    (-28.878, 38.52, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7864453B2/table-4")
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
