"""Miniature camera lens, 2 elements, 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.70921, 0.012952, -0.046046, 6.0066e-05, 2.6023e-05),
    3: (-2.41564, -0.14771, -0.0020134, -1.6147e-05, -1.0452e-07),
    4: (-1.57437, 0.059928, 0.00081765, 6.7898e-06, 4.5253e-08),
    5: (-1.37642, 0.15125, 0.0043679, 0.0004982, 1.4133e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3944, None),  # 1
    (2.263, 1.49, 1.53105),
    (-0.6, 0.2516, None),
    (-0.3228, 0.6979, 1.583641),
    (-0.6211, 0.0, None),  # 5
    (INF, 0.55, 1.516798),
    (INF, 0.8456, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6650485B2/embodiment-4")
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
