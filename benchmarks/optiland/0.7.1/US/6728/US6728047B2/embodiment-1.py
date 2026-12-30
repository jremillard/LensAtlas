"""Camera lens, 4 elements, 5.57 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.25263, -0.0202582, 0.00767839, -0.000613225, -2.27421e-05),
    5: (-0.425938, 0.00590005, 0.00441089, -0.00017451, 6.98329e-06),
    6: (-2.25148, -0.00640257, 0.000687751, -4.77388e-05, 4.36413e-07),
    7: (-1.52466, -0.0201441, 0.00249116, -0.000182733, 4.16662e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.72, 2.09, 1.58913),  # 1
    (-3.72, 0.5, 1.84666),
    (-10.614, 0.65, None),
    (-1.802, 1.37, 1.492),
    (-2.351, 0.15, None),  # 5
    (1.793, 1.03, 1.492),
    (1.739, 1.64, None),
    (INF, 0.7, 1.51633),
    (INF, 0.360578, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728047B2/embodiment-1")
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
