"""Wide-angle lens, 5 elements, 2.68 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (4.743, -0.14113, 0.061791, -0.042068, 0.032032, -0.022255, 0.0046356),
    7: (-3.832, -0.10287, 0.060235, -0.026115, 0.0069199, -0.0013203, 0.0),
    8: (1.7848, -0.053489, -0.00059874, 0.0065279, -0.0015507, 1.5094e-23, 0.0),
    9: (-0.66885, -0.027318, 0.014683, -0.013535, 0.0090042, -0.0034429, 0.00062137),
    10: (-13.762, -0.090846, 0.0059611, 0.004126, -0.0015998, 0.00019995, 0.0),
    11: (-6.1581, -0.077777, 0.018638, -0.0029214, 0.00024467, -5.3591e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (199.564, 0.8, 1.729),  # 1
    (2.498, 2.49, None),
    (5.455, 3.314, 1.804),
    (-5.455, 0.061, None),
    (INF, 0.564, None),  # 5
    (5.975, 0.35, 1.64),
    (1.724, 0.096, None),
    (2.981, 1.513, 1.535),
    (-2.413, 1.112, None),
    (2.785, 0.4, 1.64),  # 10
    (1.846, 1.5, None),
    (INF, 0.3, 1.516),
    (INF, 0.501, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8792185B2/example-6")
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
