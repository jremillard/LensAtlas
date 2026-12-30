"""Camera lens, 7 elements, 7.71 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (28.22, 0.00169, -5.5e-06, 9.682e-07, 4.12e-08),
    13: (-22.54, 0.00109, 7.34e-05, -2.45e-06, 9.66e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.4, 1.0, 1.67),  # 1
    (4.92, 6.39, None),
    (-6.31, 0.8, 1.69),
    (100.0, 2.94, 1.74),
    (-7.97, 0.1, None),  # 5
    (INF, 0.1, None),
    (10.44, 2.1, 1.72),
    (-48.88, 2.61, None),
    (10.34, 4.0, 1.5),
    (-6.78, 0.8, 1.78),  # 10
    (15.3, 1.88, None),
    (-100.0, 1.8, 1.81),
    (-12.57, 1.0, None),
    (INF, 0.7, 1.52),
    (INF, 3.78, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11906814B2/table-3")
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
