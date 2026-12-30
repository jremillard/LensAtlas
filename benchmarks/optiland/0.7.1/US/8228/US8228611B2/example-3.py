"""Projection lens, 5 elements, 10.695 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.54  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00069618, 0.00024326, 5.7052e-06, 4.9465e-07, -5.9924e-08),
    2: (0.0, -0.0051393, 6.2863e-05, 1.4176e-05, 4.3113e-07, -1.6988e-08),
    3: (0.0, -0.0011108, 0.00013185, -1.1728e-06, 3.966e-07, -5.4129e-08),
    4: (0.0, 0.0045497, 0.00010414, 2.4897e-05, -2.7072e-06, 5.7832e-08),
    8: (0.0, 0.0026914, -0.00069995, 2.4785e-05, 3.086e-07, -1.1648e-08),
    9: (0.0, -0.0032639, -0.00022009, -7.3391e-05, 1.116e-05, -8.3395e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.47584, 0.7, 1.53116),  # 1
    (11.48618, 0.21994, None),
    (172.902, 1.763714, 1.53116),
    (-4.02188, 0.1, None),
    (INF, 0.1, None),  # 5
    (4.909292, 2.324839, 1.772739),
    (171.7792, 0.1, None),
    (12.27271, 0.7, 1.631919),
    (3.090737, 8.207207, None),
    (7.527813, 2.814779, 1.53116),  # 10
    (-83.3237, 0.69248, None),
    (INF, 0.4, 1.508469),
    (INF, 0.306, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228611B2/example-3")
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
