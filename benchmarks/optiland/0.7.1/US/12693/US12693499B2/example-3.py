"""Camera lens, 8 elements, 3.851 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-15.598, 0.000215384, -1.97135e-06, -9.09837e-09, 1.64347e-10),
    2: (-0.238, 0.000246494, 1.15045e-05, 8.6943e-07, 4.48159e-09),
    14: (-1.706, -0.000892675, 7.3067e-06, -1.24302e-06, 2.55988e-08),
    15: (0.0, 0.000231995, -2.39824e-05, 9.65739e-07, -1.85082e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.219, 1.474, 1.806),  # 1
    (4.083, 5.115, None),
    (-7.974, 3.347, 1.569),
    (-13.952, 0.12, None),
    (14.682, 1.519, 1.871),  # 5
    (-52.714, 0.488, None),
    (INF, 2.791, None),
    (14.904, 1.728, 1.773),
    (-84.411, 0.12, None),
    (9.021, 3.601, 1.593),  # 10
    (-9.172, 0.005, 1.517),
    (-9.172, 0.55, 1.87),
    (13.245, 0.873, None),
    (8.421, 1.901, 1.619),
    (-49.122, 0.3, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 3.778, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12693499B2/example-3")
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
