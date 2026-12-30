"""Infrared projection lens, 2 elements, 3.33 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.82939, 0.097377, 0.064112, -0.0088674, 0.20174, -0.31401, 0.26378),
    4: (0.96178, 0.16402, 1.6662, -15.508, 116.28, -409.82, 630.48),
    5: (-0.5979, -0.75849, -2.1847, 8.482, -82.079, 266.7, -483.49),
    6: (-0.035047, 0.066227, 0.31175, -1.3015, 5.0866, -8.8577, 6.9202),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.05, None),  # 1
    (INF, 0.05, None),
    (0.979, 1.107, 1.6112),
    (1.343, 0.783, None),
    (-0.876, 1.03, 1.6112),  # 5
    (-0.813, 0.63, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466451B2/embodiment-5")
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
