"""Wide-angle lens, 7 elements, 2.24 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.01028, -0.00475, 0.000166, -9.8e-05, 1.12e-05),
    6: (-0.18758, -0.00073, 0.000548, -0.00011, 2.4e-05),
    13: (-0.788, -0.00539, 0.000305, -1.3e-05, 2.65e-07),
    14: (-5.95155, -0.00404, 0.00019, -9.1e-06, 6.75e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.0, 0.7, 1.7725),  # 1
    (3.3, 2.1356, None),
    (28.8197, 0.5, 1.5891),
    (2.3418, 1.5235, None),
    (-16.5, 1.8, 1.5311),  # 5
    (-9.5605, 0.1, None),
    (8.4557, 2.2, 1.5174),
    (-3.8111, 0.0, None),
    (INF, 1.8487, None),
    (5.0173, 2.6, 1.5891),  # 10
    (-3.0, 0.48, 1.8051),
    (5.3655, 0.2453, None),
    (4.371, 3.0212, 1.5311),
    (-5.3017, 1.2788, None),
    (INF, 0.8, 1.5167),  # 15
    (INF, 0.7625, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11448857B2/example-1")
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
