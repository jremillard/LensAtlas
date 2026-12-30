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
    8: (0.0, -0.25965, 0.038331, 0.01306, -0.0039414),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2864, 1.51633),  # 1
    (0.7558, 0.7762, None),
    (15.9736, 0.8808, 1.84666),
    (-1.774, 0.0556, None),
    (INF, 1.2065, None),  # 5
    (4.2603, 0.1934, 1.84666),
    (2.0223, 0.8391, 1.60311),
    (-21.2507, 0.2233, None),
    (2.7621, 0.522, 1.51633),
    (INF, 0.9548, 1.54814),  # 10
    (INF, 0.2546, 1.52287),
    (INF, -0.08740328, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-3")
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
