"""Two-lens camera lens, telephoto position, f = 46.53 mm, F/11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 0.0003331735, -2.999852e-05, 2.0609e-05, -3.665477e-06, -1.077e-07, 1.144493e-07, -9.815623e-09),
    5: (0.0, 0.0002473666, -5.835636e-06, 3.904813e-06, -4.983947e-07, 2.350041e-08, 5.129185e-10, -5.78602e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.7488, 2.499, 1.5187),  # 1
    (INF, 2.161, None),
    (INF, 1.664, None),
    (-8.9106387681, 2.5, 1.595),
    (-10.0502310548, 42.54, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6873473B2/example-1-telephoto")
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
out["bf"] = None  # this program cannot calculate it
out["lens_1_f"] = None  # this program cannot calculate it
out["lens_2_f"] = None  # this program cannot calculate it
print(json.dumps(out))
