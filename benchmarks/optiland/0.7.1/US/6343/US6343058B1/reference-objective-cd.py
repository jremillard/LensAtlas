"""DVD objective used for CD at 785 nm with a light source 65 mm away, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it
DISTANCE = 65.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.51828, 0.000262089, -0.000115589, -2.28469e-05, -9.47513e-06),
    2: (14.682633, 0.0080395, -0.00219719, 0.000362251, -2.57317e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.11872, 1.795, 1.582),  # 1
    (-15.34382, 1.7041878848, None),
    (INF, 1.2, 1.573),
    (INF, 0.0, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6343058B1/reference-objective-cd")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
