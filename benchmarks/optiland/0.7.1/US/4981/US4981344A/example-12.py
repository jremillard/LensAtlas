"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.1643e-08, -7.0937e-12, -9.6721e-15, 1.0735e-16, 0.0),
    2: (0.0, 1.6835e-18, 7.7078e-19, 3.8007e-19, 4.4203e-17, 2.0398e-19),
    16: (0.0, -1.6835e-18, -7.7078e-19, -3.8007e-19, -4.4203e-17, -2.0398e-19),
    17: (0.0, 3.1643e-08, 7.0937e-12, 9.6721e-15, -1.0735e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2668.3, 2.5, 1.584),  # 1
    (226.47, 0.6, None),
    (26.76, 6.5, 1.744),
    (46.13, 0.8, None),
    (29.83, 2.2, 1.683),  # 5
    (19.53, 3.6, None),
    (63.23, 3.2, 1.4914),
    (126.81, 4.5, None),
    (INF, 4.5, None),
    (-126.81, 3.2, 1.4914),  # 10
    (-63.23, 3.6, None),
    (-19.53, 2.2, 1.683),
    (-29.83, 0.8, None),
    (-46.13, 6.5, 1.744),
    (-26.76, 0.6, None),  # 15
    (-226.47, 2.5, 1.584),
    (2668.3, 256.709, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-12")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
