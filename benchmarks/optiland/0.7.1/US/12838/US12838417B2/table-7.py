"""Wide-angle lens, 6 elements, 2.26 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.00929, 0.0481, -0.103, 0.139, -0.0909, 0.0227),
    4: (0.0, 0.0342, 0.0962, -0.251, 0.396, -0.297, 0.0902),
    11: (0.0, -0.00646, 0.00296, -0.00112, 0.000245, -2.76e-05, 1.15e-06),
    12: (0.0, 0.00352, 0.00236, -0.000686, 0.000113, -9.59e-06, 2.79e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.783, 1.683, 1.911),  # 1
    (1.445, 1.057, None),
    (-22.342, 0.403, 1.667),
    (-9.961, 0.25, None),
    (INF, 0.25, None),  # 5
    (-9.186, 1.728, 1.749),
    (-2.126, 0.1, None),
    (5.873, 2.216, 1.55),
    (-3.056, 0.5, 1.986),
    (24.323, 0.1, None),  # 10
    (5.604, 2.049, 1.513),
    (-4.262, 0.148, None),
    (INF, 0.21, 1.517),
    (INF, 1.852, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 0.055, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12838417B2/table-7")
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
