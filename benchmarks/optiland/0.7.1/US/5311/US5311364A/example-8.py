"""Reproduction lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.00816, -9.62302e-07, 1.20808e-09, 2.17664e-11, -2.24779e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.326, 6.377, 1.72916),  # 1
    (96.093, 2.444, 1.78472),
    (37.303, 0.1, None),
    (13.374, 2.782, 1.84666),
    (9.833, 10.434, None),  # 5
    (-8.412, 2.428, 1.74077),
    (-11.034, 0.1, None),
    (-95.304, 1.0, 1.68893),
    (71.382, 5.506, 1.72916),
    (-20.206, 27.235, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.15743, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-8")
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
