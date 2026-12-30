"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (151.6475, -0.21628, 0.30208, -1.2104, 0.71578),
    3: (-2.9151, -0.20522, -0.022638, 0.059992, -0.095552),
    4: (3.6058, 0.052938, -0.048469, 0.044066, 0.002417),
    5: (-6.2499, -0.019244, 0.042544, -0.033552, 0.0097446),
    6: (0.0, -0.11018, 0.098531, -0.040642, 0.0046017),
    7: (-5.6092, -0.03711, -0.00011639, 0.010065, -0.0030086),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-12.6294, 1.073, 1.52542),
    (-0.7143, 0.1409, None),
    (-2.957, 0.6, 1.58423),
    (0.8935, 0.3713, None),  # 5
    (3.345, 1.3104, 1.52542),
    (-2.1798, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.695, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-4")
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
