"""Wide-angle lens, 7 elements, 1.21 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00594577, -0.0007019339, 5.341085e-05, -1.960371e-06, 3.028031e-08),
    4: (-1.0, 0.007913306, -0.0004419331, 0.000100063, -2.060385e-05, 3.270284e-06),
    7: (0.0, -0.00400992, 0.0001848761, -4.211e-05, 0.0, 0.0),
    16: (0.0, -0.005856829, 0.0001595434, -2.576744e-05, 8.636259e-07, 0.0),
    17: (0.0, 0.01344493, -0.0006731368, 5.416242e-06, 3.418867e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.797, 0.9, 1.835),  # 1
    (3.919, 1.83, None),
    (20.589, 0.6, 1.74),
    (2.972, 2.63, None),
    (-3.587, 0.4, 1.593),  # 5
    (35.081, 1.04, None),
    (6.149, 1.4, 1.805),
    (-5.47, 0.5, None),
    (INF, 0.2, None),
    (INF, 1.75, 1.834),  # 10
    (INF, 1.75, 1.834),
    (INF, 0.5, None),
    (4.415, 1.74, 1.722),
    (-3.0, 0.3, 1.881),
    (5.362, 0.67, None),  # 15
    (3.686, 2.2, 1.621),
    (-3.55, 0.61, None),
    (INF, 0.3, 1.517),
    (INF, 0.3, None),
    (INF, 0.5, 1.517),  # 20
    (INF, 0.53, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564404B2/embodiment-1")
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
