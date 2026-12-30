"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (8.1966, -0.031174, 0.062154, -0.036541, 0.016101),
    5: (-57.0316, 0.05598, -0.046238, 0.012293, 0.0),
    6: (0.0, 0.091922, -0.050945, 0.0096274, 0.0),
    7: (-0.3738, 0.025736, 0.0035168, -0.00056535, 0.0003378),
    8: (-3.0464, -0.031383, -0.0010264, 0.0014742, -0.00012517),
    9: (-2.1898, -0.045943, 0.0084927, -0.0010401, 6.3153e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.7742, 0.8625, 1.60311),
    (-17.906, 0.3632, None),
    (-3.9643, 0.6, 1.57268),
    (4.2871, 0.2022, None),  # 5
    (22.7387, 1.0168, 1.50913),
    (-2.9109, 0.2, None),
    (1.8904, 1.0, 1.50913),
    (1.5825, 1.5109, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-4")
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
