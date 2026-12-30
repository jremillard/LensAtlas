"""Camera lens, 5 elements, 4.46 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.001109, 4.5664e-05, -6.2569e-06, 0.0),
    10: (0.0, 0.0028944, -0.00012487, 1.605e-05, -5.7076e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (331.274, 0.97, 1.58313),  # 1
    (4.498, 8.19, None),
    (INF, 1.0, None),
    (32.504, 1.52, 1.7859),
    (-14.192, 3.38, None),  # 5
    (5.414, 3.3, 1.60311),
    (-9.668, 0.8, 1.7847),
    (5.633, 1.83, None),
    (6.853, 2.37, 1.58913),
    (-10.837, 1.25, None),  # 10
    (INF, 0.83, 1.51633),
    (INF, 1.33, 1.54771),
    (INF, 0.5, None),
    (INF, 0.62, 1.51633),
    (INF, 1.02, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6339508B1/embodiment-11")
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
