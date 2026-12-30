"""Infrared projection lens, 3 elements, 4.48 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.5338, -0.016683, 0.65136, -0.8196, -5.5711, 27.162, -43.388, 25.09),
    4: (-127.56, 0.95327, -1.9955, -5.4293, 39.36, 65.879, -635.99, 941.13),
    5: (-400.49, -2.455, 10.158, -33.434, -243.23, 1283.9, 13611.0, -93383.0),
    6: (-0.4424, -1.9139, 5.2082, 207.62, -672.58, -30922.0, 382950.0, -1457300.0),
    7: (2.369, 0.11735, -1.6228, -28.419, 404.69, -1969.6, 4419.6, -3778.8),
    8: (-0.74157, -0.2283, 1.1032, -14.874, 51.534, -25.985, -203.06, 307.89),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.43, None),  # 1
    (INF, -0.43, None),
    (0.895, 0.728, 1.62),
    (2.237, 0.73, None),
    (5.548, 0.213, 1.62),  # 5
    (0.433, 0.609, None),
    (-1.976, 0.53, 1.62),
    (-0.685, 0.5, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11635599B2/embodiment-1")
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
