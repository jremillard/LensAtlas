"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, -0.0012677, 0.013626, -0.0010468, 8.2808e-07),
    8: (0.0, -0.28698, 0.022277, 0.0020339, -0.00030968),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (90.9302, 0.4011, 1.51633),  # 1
    (0.8938, 1.1054, None),
    (-9.7941, 1.2474, 1.84666),
    (-2.2534, 0.0747, None),
    (INF, 1.6148, None),  # 5
    (3.8553, 0.2169, 1.84666),
    (2.1578, 1.2396, 1.56873),
    (-42.2973, 0.2023, None),
    (5.2064, 0.7308, 1.51633),
    (INF, 1.3369, 1.54814),  # 10
    (INF, 0.3565, 1.52287),
    (INF, -0.04512978, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
