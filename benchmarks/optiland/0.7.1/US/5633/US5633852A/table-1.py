"""Collimator for a laser diode, 8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.784, -2.6953e-06, -5.4087e-07, -4.1566e-08, -9.3681e-09),
    2: (0.0, 0.0, -7.7473e-07, -9.7834e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.441, 2.0, 1.43107),  # 1
    (-13.337, 4.75, None),
    (INF, 0.25, 1.51072),
    (INF, 2.0, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633852A/table-1")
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
out["bf_total"] = None  # this program cannot calculate it
print(json.dumps(out))
