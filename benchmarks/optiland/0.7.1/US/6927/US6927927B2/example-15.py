"""Miniature camera lens, 3 elements, 4.057 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.7782, 0.0061057, 0.0014542, -0.00049868, 0.00016539),
    2: (15.0, 0.006122, -0.00075168, 0.0015948, -1.7231e-05),
    4: (-0.15567, 0.0061538, -0.21453, 0.30585, -0.20991),
    5: (-0.63493, -0.044642, 0.012082, 0.0088202, -0.0056296),
    6: (-3.0, -0.14745, 0.032555, 0.0043398, -0.002272),
    7: (-2.9045, -0.097978, 0.023732, -0.0025696, -4.0956e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.887, 1.137, 1.53048),  # 1
    (50.974, 0.745, None),
    (INF, 0.5, None),
    (-3.04, 1.696, 1.53048),
    (-1.374, 0.1, None),  # 5
    (1.971, 0.7, 1.5834),
    (1.157, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.6779026, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-15")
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
