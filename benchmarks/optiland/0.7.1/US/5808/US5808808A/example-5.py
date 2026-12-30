"""Wide-angle lens, 5 elements, 20.05 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.2473e-05, -1.8729e-09, 4.3622e-11, 3.1518e-14),
    8: (0.0, 0.00010234, 2.4585e-07, -2.8007e-08, 9.4508e-10),
    10: (0.0, -1.0922e-05, 6.7658e-08, -2.4908e-09, 1.38e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.8162, 1.9, 1.62045),  # 1
    (11.4888, 9.506, None),
    (72.1434, 2.5, 1.6968),
    (-94.997, 9.54, None),
    (INF, 1.54, None),  # 5
    (9.7367, 2.053, 1.80518),
    (7.0012, 3.192, 1.48749),
    (-23.4907, 10.77, None),
    (-7.0641, 2.0, 1.68893),
    (-15.9356, 7.016958, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-5")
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
