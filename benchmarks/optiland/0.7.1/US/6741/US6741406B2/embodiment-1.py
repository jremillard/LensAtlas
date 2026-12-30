"""Optical disc lens, 2 elements, 1.7644 mm, f/0.588. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.547154, 0.00352965, -2.97628e-05, 0.000817575, -0.000672788, 0.000182666, -2.57842e-05, -3.68467e-06),
    2: (53.376623, 0.0135569, -0.00981308, -0.000864608, 0.000911478, 0.000366842, -0.000261076, -3.65166e-05),
    3: (0.166987, -0.014044, -0.0241664, 0.00904842, -0.0312037, 0.0417409, -0.0136725, -0.00756099),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.67214, 1.8, 1.6056),  # 1
    (13.5296, 0.096, None),
    (1.45892, 1.278616, 1.6056),
    (INF, 0.13, None),
    (INF, 0.1, 1.5302),  # 5
    (INF, -0.004021955, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6741406B2/embodiment-1")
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
