"""Camera lens, 4 elements, 100 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.00042, 6.352721e-09, -1.346192e-10, -4.937747e-14, 1.79863e-17),
    8: (-0.2702617, 7.780146e-09, 1.064193e-10, 8.590488e-14, 2.314242e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.769, 9.718, 1.85555),  # 1
    (86.371, 2.915, None),
    (29.635, 11.661, 1.85413),
    (76.339, 0.967, None),
    (80.193, 2.74, 1.85136),  # 5
    (16.109, 34.251, None),
    (-241.352, 15.548, 1.56054),
    (-31.706, 59.840887, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969883A/example-2")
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
