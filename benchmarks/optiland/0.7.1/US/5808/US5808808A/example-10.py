"""Camera lens, 5 elements, 20.05 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.284e-06, 1.2264e-07, -9.0113e-10, 2.8559e-12),
    6: (0.0, 2.7182e-05, -2.0372e-06, 0.0, 0.0),
    8: (0.0, -4.4588e-05, -4.2431e-06, 7.312e-08, -5.1848e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (67.1433, 1.9, 1.497),  # 1
    (15.1994, 32.539, None),
    (11.5686, 4.919, 1.7859),
    (5.6481, 5.171, 1.603),
    (-21.88, 0.609, 1.7552),  # 5
    (-48.7502, 1.0, None),
    (INF, 15.361, None),
    (-13.4149, 1.5, 1.497),
    (-34.1205, 7.028497, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-10")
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
