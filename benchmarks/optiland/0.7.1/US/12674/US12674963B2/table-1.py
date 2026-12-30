"""Camera lens, 7 elements, 3.325 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.070642, -0.0024369, -0.00046737, -1.1169e-05, -2.0495e-05),
    9: (-7.515, 0.011083, -0.0072883, 0.0011135, -6.7702e-05),
    10: (-20.4, -0.014445, 0.0022319, -5.912e-05, -5.2918e-06),
    11: (0.83447, -0.022231, -0.00034868, 0.001026, -0.00017444),
    12: (2.652, 0.020724, -0.0089739, 0.0018565, -0.00014093),
    13: (2.7857, 0.016853, -0.00125, -4.0621e-05, 4.9122e-05),
    14: (18.21, -0.026214, 0.0010575, -0.0002805, 3.786e-05),
    15: (-26.076, -0.020768, 0.0017587, -0.00016205, 9.8983e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.572, 0.805, 1.773),  # 1
    (3.657, 2.965, None),
    (-3.738, 1.846, 1.517),
    (-7.191, 0.2, None),
    (8.541, 4.093, 1.804),  # 5
    (-8.541, 0.1, None),
    (INF, 0.1, None),
    (5.711, 2.0, 1.5365),
    (-4.637, 0.08, None),
    (-6.404, 0.519, 1.6397),  # 10
    (3.315, 0.431, None),
    (7.402, 1.618, 1.5365),
    (-5.067, 0.543, None),
    (11.466, 0.6, 1.5365),
    (7.272, 0.39, None),  # 15
    (INF, 0.4, 1.517),
    (INF, 1.8, None),
    (INF, 0.4, 1.517),
    (INF, 0.11, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12674963B2/table-1")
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
