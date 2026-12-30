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
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.4464, -0.015236, 0.029696, -0.018646, 0.011479),
    5: (-72.6121, 0.059393, -0.045685, 0.0063494, 0.0),
    6: (0.0, 0.081807, -0.03284, 0.003236, 0.0),
    7: (0.0351, -0.031521, 0.034947, -0.0058668, 0.00081743),
    8: (-5.1533, -0.042264, -0.00068941, 0.0020097, -0.00018108),
    9: (-1.512, -0.087478, 0.016023, -0.001889, 0.00010554),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.0692, 0.8643, 1.60311),
    (-9.7138, 0.4067, None),
    (-3.1668, 0.6274, 1.57268),
    (4.6548, 0.2073, None),  # 5
    (155.1654, 1.0145, 1.50913),
    (-2.6924, 0.2, None),
    (1.7906, 0.9873, 1.50913),
    (1.651, 1.6285, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2357, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-6")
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
