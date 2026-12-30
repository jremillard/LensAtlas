"""Endoscope objective, 7 elements, 0.588 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.03  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0488513, -0.0232544, 0.00396655, 0.000134335),
    6: (0.0, 0.00210465, -0.00518526, 0.000848642, -6.04811e-05),
    16: (0.0, 0.0428587, 0.0308236, -0.0279936, 0.00868532),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.416667, 1.7682),  # 1
    (1.12833, 0.716667, None),
    (-3.66667, 0.458333, 1.9343),
    (-3.13864, 0.083333, None),
    (-6.14499, 1.5, 1.5163),  # 5
    (2.88252, 1.143789, None),
    (INF, 0.666667, 1.5163),
    (INF, 0.05, None),
    (INF, 0.166667, None),
    (10.5, 1.133333, 1.816),  # 10
    (-6.47879, 0.166667, None),
    (3.75, 1.681428, 1.816),
    (-3.22553, 0.416667, 1.9343),
    (22.71414, 0.166667, None),
    (3.33333, 1.35, 1.5163),  # 15
    (-3.14155, 0.583333, None),
    (INF, 0.833333, 1.5163),
    (INF, 0.833333, 1.5163),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563040B2/example-6")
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
