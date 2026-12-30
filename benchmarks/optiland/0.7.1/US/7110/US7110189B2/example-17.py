"""Camera lens, 3 elements, 25 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.48366, 0.000109084, -1.56171e-06, -3.66492e-07, 3.92991e-08),
    5: (-0.22995, 0.000574539, 7.88293e-06, -1.50479e-07, 4.13241e-09),
    6: (-0.16496, 0.000739552, 1.14514e-06, -8.09143e-08, 1.02314e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.658, 2.65, 1.492),  # 1
    (8.11, 2.6, None),
    (INF, 2.4, None),
    (106.122, 4.42, 1.492),
    (-6.255, 3.58, None),  # 5
    (-8.214, 1.6, 1.492),
    (40.858, 11.69753, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-17")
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
