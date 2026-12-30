"""Camera lens, 4 elements, 5.57 mm, f/2.89. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-3.28704, -0.0213513, 0.0140901, -0.00472643, 0.00090006, -7.3214e-05),
    5: (-0.0930905, 0.0180019, 0.00478605, -0.000337794, -4.73613e-05, 1.35961e-05),
    6: (-2.43176, -0.000729037, -0.000123875, -2.96179e-05, -3.06137e-09, 1.67186e-07),
    7: (-1.00536, -0.0262706, 0.00253339, -0.000205551, 6.19328e-06, -6.07915e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.245, 2.36, 1.48749),  # 1
    (-2.493, 0.56, 1.84666),
    (-3.799, 0.51, None),
    (-1.333, 1.19, 1.492),
    (-2.434, 0.1, None),  # 5
    (1.601, 1.01, 1.492),
    (1.739, 1.71, None),
    (INF, 0.7, 1.51633),
    (INF, 0.328969, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728047B2/embodiment-3")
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
