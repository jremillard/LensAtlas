"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.0079514),
    13: (0.0, -0.026623),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.1623, 0.7273, 1.49109),  # 1
    (1.6598, 1.251, None),
    (19.6061, 1.1736, 1.788),
    (1.9317, 1.0628, None),
    (INF, 0.1119, None),  # 5
    (14.1042, 1.2096, 1.58913),
    (-2.9033, 0.6212, None),
    (-17.7424, 1.1115, 1.58913),
    (-3.1102, 0.1372, None),
    (6.4185, 2.1674, 1.618),  # 10
    (-2.284, 0.2467, 1.84666),
    (-8.1806, 0.6832, None),
    (2.5389, 2.505, 1.49109),
    (INF, -0.04680429, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867546A/embodiment-8")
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
