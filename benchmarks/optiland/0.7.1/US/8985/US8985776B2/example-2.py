"""Projection lens, 5 elements, 16.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.001113, 4e-05, 6.261e-07, 3.147e-08, -2.881e-10),
    2: (-0.08321, 0.0001146, 6.685e-05, 2.589e-06, -5.9e-08),
    3: (-0.01518, 0.0003529, 2.023e-06, 5.167e-07, 2.944e-08),
    4: (-0.04314, -0.0001926, -2.314e-05, -1.868e-08, -6.877e-08),
    5: (-2.945, -0.001271, 7.105e-05, 3.07e-06, -1.689e-07),
    6: (-0.1503, 0.001067, 3.314e-05, 5.425e-07, 2.83e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.225, 6.31, 1.63191),  # 1
    (3.794, 1.07, None),
    (6.68, 1.84, 1.8061),
    (11.98, 1.4, None),
    (-5.463, 2.18, 1.63191),  # 5
    (-10.814, 0.47, None),
    (33.93, 4.23, 1.497),
    (-6.39, 0.5, None),
    (INF, 0.7, 1.51007),
    (INF, 12.47, None),  # 10
    (11.07, 3.0, 1.84666),
    (16.07, 1.6, None),
    (INF, 0.62, 1.51007),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8985776B2/example-2")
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
