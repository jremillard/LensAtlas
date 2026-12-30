"""Endoscope objective, 4 elements, 1 mm, f/4.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.039178, -0.0057259),
    9: (0.0, -0.025386, 0.0042102),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.9504, 0.7005, 1.883),  # 1
    (0.964, 0.8875, None),
    (INF, 0.8929, 1.52287),
    (INF, 0.2273, None),
    (19.0928, 1.3545, 1.72916),  # 5
    (-2.4303, 0.0962, None),
    (INF, 1.3736, 1.52),
    (INF, 0.3336, None),
    (2.8398, 1.5085, 1.60311),
    (-1.6896, 0.4377, 1.84666),  # 10
    (-3.2673, 0.7074, None),
    (INF, 2.2115, 1.51633),
    (INF, -0.043412, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175650A/embodiment-15")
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
