"""Projection television lens 117.4 mm f/1.0 with three plastic lenses and room for a mirror. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 1.194e-07, -1.066e-11, 2.273e-15, -7.673e-20),
    4: (-1.0, 3.971e-07, 2.482e-11, -2.71e-14, 4.807e-18),
    5: (-1.0, 1.488e-06, -1.112e-09, 1.395e-12, -6.276e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (167.81, 16.0, 1.492),  # 1
    (1230.59, 114.0, None),
    (68.56, 30.69, 1.492),
    (-207.25, 58.65, None),
    (-47.89, 3.0, 1.492),  # 5
    (INF, 0.1057456, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4526442A/table-2")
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
