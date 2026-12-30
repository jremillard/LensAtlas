"""Camera lens, 2 elements, 2.75 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-9.345, -0.31124, -0.011619, 0.060955, 0.020131),
    3: (0.0557, -0.00070484, -0.009738, -0.026776, -0.0075055),
    4: (-0.70686, 0.027421, -0.020416, 0.020119, -0.0053439),
    5: (-0.84507, 0.12355, 0.015674, 0.012923, 0.0033139),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.25, None),  # 1
    (-1.4813, 1.1, 1.50614),
    (-1.3948, 0.1, None),
    (1.2881, 1.1, 1.50614),
    (1.7046, 1.67, None),  # 5
    (INF, 0.8, 1.5168),
    (INF, 0.02616499, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813101B2/embodiment-1")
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
out["f1_f2"] = None  # this program cannot calculate it
print(json.dumps(out))
