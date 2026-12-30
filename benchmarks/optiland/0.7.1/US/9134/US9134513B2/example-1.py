"""Projection lens for a microparticle device, 5 elements, 17.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.88  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.87164, -5.42e-05, -6.37e-07, 2.14e-09),
    2: (-0.86402, -0.00013886247, -2.7e-06, 1.27e-08),
    9: (-2.57878, -1e-05, 1.28e-07, -4.34e-10),
    10: (-0.00347, 8.09e-05, 1.55e-08, 6.268e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.876157, 5.0, 1.5356),  # 1
    (5.408633, 12.7951, None),
    (17.92149, 3.776102, 1.77),
    (-938.597, 7.771521, None),
    (INF, 5.405857, None),  # 5
    (-8.57906, 3.0, 1.85),
    (-108.036, 5.375016, 1.5),
    (-11.7355, 0.1, None),
    (20.02679, 8.059827, 1.53),
    (-14.8362, 18.71721, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134513B2/example-1")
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
