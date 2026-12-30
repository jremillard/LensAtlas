"""Miniature camera lens, 2 elements, 4.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.84304, 0.0, 0.0626507, 0.0, -0.00719804, 0.0, -0.00266734, 0.0, 0.000590432),
    2: (-0.9835552, 0.0, -0.0447957, 0.0, 0.039883, 0.0, 0.00352573, 0.0, -0.00375426),
    3: (-1.660892, -0.0443633, -0.0107778, 0.00291104, -0.00703438, 3.98854e-06, 0.00341426, -1.21763e-06, -0.000421151),
    4: (-0.607644, -0.0586307, 0.0362928, 0.000523099, -0.021368, 5.33612e-05, 0.00445067, 4.45457e-06, -0.000337268),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.2884, 1.3145, 1.51081),  # 1
    (3.2566, 0.585, None),
    (1.7641, 1.2, 1.51081),
    (3.375, 2.1, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6842295B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
