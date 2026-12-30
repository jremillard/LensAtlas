"""Projection television lens with a thin correction lens, 6 lenses, f = 169.6 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.31e-07, -3.115e-11, 1.117e-15, -4.454e-19, 7.641e-23, -3.878e-27),
    2: (0.0, -1.901e-07, -2.372e-11, 1.94e-15, -3.978e-19, 6.081e-23, -3.494e-27),
    9: (0.0, -2.135e-08, -3.129e-11, -1.604e-14, 2.514e-19, 2.123e-21, -2.994e-25),
    10: (0.0, 1.728e-07, -6.89e-11, 1.558e-15, 1.647e-18, 1.056e-21, -1.015e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (283.871, 21.7, 1.491),  # 1
    (-1056.263, 49.8, None),
    (-329.768, 7.4, 1.673),
    (137.72, 0.74, None),
    (142.596, 30.0, 1.589),  # 5
    (-277.752, 0.25, None),
    (133.119, 32.4, 1.517),
    (-253.947, 62.1, None),
    (-1569.033, 10.0, 1.491),
    (3665.023, 36.42, None),  # 10
    (-69.434, 8.0, 1.517),
    (-70.013, 18.0, 1.41),
    (INF, -4.337437, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-1")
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
