"""Camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.000281064, -1.23905e-07, -3.28454e-07, -6.46235e-08, 6.40351e-10, 2.43108e-10, -1.43494e-12, -1.6381e-13, -6.52655e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.58, 9.22, 1.7725),  # 1
    (109.33, 2.92, None),
    (-231.13, 5.71, 1.72151),
    (27.04, 5.24, None),
    (71.64, 6.46, 1.80619),  # 5
    (-50.49, 0.21, None),
    (-64.69, 3.04, 1.58267),
    (596.64, 3.09, None),
    (INF, 69.87917, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4695134A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
