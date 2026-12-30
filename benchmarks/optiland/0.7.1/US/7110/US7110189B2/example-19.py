"""Camera lens, 3 elements, 26 mm, f/4. Optiland 0.7.1.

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
    1: (-0.2864, -0.00018592, -5.1408e-07, -2.3526e-07, 3.1365e-09),
    5: (0.51976, 3.8014e-05, 8.4662e-07, -1.0219e-08, 2.9832e-10),
    7: (10.38337, 0.00012059, -1.3401e-06, 1.2102e-08, -3.9493e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.403, 1.58, 1.492),  # 1
    (13.121, 1.64, None),
    (INF, 2.86, None),
    (33.585, 3.57, 1.492),
    (-9.762, 4.55, None),  # 5
    (-7.552, 1.8, 1.492),
    (-39.671, 12.84006, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-19")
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
