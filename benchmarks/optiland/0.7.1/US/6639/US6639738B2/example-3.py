"""Camera lens, 3 elements, 5.62 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0005491421, 8.891758e-07, -2.265144e-10, 2.292715e-12),
    2: (0.0, 0.003796533, -3.1582e-07, -1.899757e-10, -6.627839e-13),
    3: (0.0, -0.0007216721, -7.96463e-07, -3.483494e-10, -7.089969e-13),
    4: (0.0, -4.793157e-05, 1.0961e-06, 1.800984e-10, -7.936574e-13),
    5: (0.0, -0.0007216721, -7.96463e-07, -3.483494e-10, -7.089969e-13),
    6: (0.0, -4.793157e-05, 1.0961e-06, 1.800984e-10, -7.936574e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.748, 1.6, 1.49217),  # 1
    (5.475, 1.1, None),
    (15.237, 2.7, 1.49217),
    (-5.524, 0.2, None),
    (15.237, 2.7, 1.49217),  # 5
    (-5.524, 4.0, None),
    (INF, 1.0, 1.51825),
    (INF, 3.629542, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6639738B2/example-3")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
