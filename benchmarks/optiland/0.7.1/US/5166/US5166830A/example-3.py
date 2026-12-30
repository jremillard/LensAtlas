"""Two-lens aspheric bar code reader lens, 21.69 mm, f/11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.5672, -9.2056e-05, -2.3176e-08, -3.3119e-07, -1.4369e-09),
    2: (2.8733, -0.00013242, -6.8494e-05, 1.7196e-06, 2.6888e-18),
    4: (2.8733, 0.00013242, 6.8494e-05, -1.7196e-06, -2.6888e-18),
    5: (0.5672, 9.2056e-05, 2.3176e-08, 3.3119e-07, 1.4369e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.9845, 3.25, 1.7254),  # 1
    (6.3841, 2.5, None),
    (INF, 2.5, None),
    (-6.3841, 3.25, 1.7254),
    (-5.9845, 23.493, None),  # 5
    (INF, 0.7, 1.514),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166830A/example-3")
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
out["f1"] = focal_length(lens)
print(json.dumps(out))
