"""Wide-angle lens, 7 elements, 1.517 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0077679, 0.00057406, 0.00010166, 4.9333e-06, -3.3705e-07),
    6: (-5.2609, -0.00022839, -0.0023626, 0.0017896, -0.00043271, 8.712e-05),
    10: (0.0, 0.0017843, -0.0036582, 0.0047222, -0.0019787, 0.0001554),
    11: (0.0, -0.069696, 0.027876, -0.015212, 0.0054528, -0.0017209),
    12: (0.0, -0.030812, 0.01073, -0.0027698, 0.0005193, -2.0319e-05),
    13: (-6.8067, -0.0044136, 0.00077472, -0.00038967, 7.9255e-05, -8.9638e-06),
    14: (0.0, 0.0020513, -0.00017451, -3.3349e-05, 2.0447e-06, 3.5016e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.2, 1.0, 1.77),  # 1
    (3.8, 2.92, None),
    (19.3, 0.5, 1.77),
    (2.4, 1.3, None),
    (-25.9, 0.85, 1.54),  # 5
    (4.5, 0.4, None),
    (4.7, 2.4, 1.92),
    (-23.4, 0.244, None),
    (INF, 0.174, None),
    (4.4, 2.1, 1.54),  # 10
    (-1.8, 0.58, 1.64),
    (10.0, 0.558, None),
    (3.3, 2.5, 1.59),
    (-4.7, 0.1, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 0.5, None),
    (INF, 0.4, 1.52),
    (INF, 2.255473, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12443010B2/table-1")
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
