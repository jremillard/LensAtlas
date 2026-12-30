"""Camera lens, 5 elements, 5.15 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-547.801, -0.000307806, 0.000279551, -2.65951e-05, 1.1933e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.112, 0.7, 1.60311),  # 1
    (3.435, 3.6, None),
    (6.261, 1.6, 1.804),
    (-10.791, 1.38, None),
    (INF, 1.82, None),  # 5
    (-2.97, 0.7, 1.84666),
    (30.38, 0.11, None),
    (-866.466, 2.1, 1.7725),
    (-4.314, 0.2, None),
    (6.536, 2.5, 1.58313),  # 10
    (-34.312, 2.37, None),
    (INF, 2.5, 1.51633),
    (INF, 1.001067, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940662B2/example-1")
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
