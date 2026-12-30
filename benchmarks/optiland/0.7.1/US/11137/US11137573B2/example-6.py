"""Dot projector lens, 3 lenses, 3.61 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-9.5345, 0.001196, 0.24802, -0.22374, 0.56552, -0.99505),
    2: (-2.0031, -0.34922, 0.60953, -0.88702, 1.3545, -1.2899),
    3: (1.6115, -1.6735, 9.3122, -20.874, 25.616, 10.551),
    4: (-11.1385, 0.003597, 4.0683, -13.595, 30.584, -34.256),
    5: (-99.0, -0.08759, 0.044488, -0.01582, 0.016401, 0.005963),
    6: (-0.2983, -0.01427, -0.01, -0.00321, -0.00496, 0.000218),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.1112, 0.5184, 1.74),  # 1
    (-1.9871, 0.4871, None),
    (-0.9304, 0.3, 1.55),
    (1.0504, 0.7562, None),
    (117.8825, 0.8875, 1.55),  # 5
    (-1.1177, 0.05, None),
    (INF, 500.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137573B2/example-6")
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
