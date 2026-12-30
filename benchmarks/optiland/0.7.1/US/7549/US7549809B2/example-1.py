"""Miniature camera lens, 4 elements, 5.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.6485, -0.0086696, -0.001753, -0.00047532, 0.0, 0.0),
    3: (0.5961, 0.001049, -0.00053218, 0.00014869, 0.0, 0.0),
    4: (-0.46944, 0.031433, -0.0024853, 0.0012762, 0.0, 0.0),
    6: (-2.3224, -0.018417, 0.0043578, -0.00057538, 5.1e-05, -2.0431e-06),
    7: (-1.62841, -0.019277, 0.0013051, -6.8297e-05, 4.8217e-06, -6.4744e-07),
    8: (-2.0, -0.021057, 0.0018409, -8.9877e-05, -6.5085e-07, 1.0551e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (7.962, 2.14, 1.5168),
    (-2.876, 1.003, None),
    (-1.615, 0.7, 1.5834),
    (-17.223, 1.65, 1.53048),  # 5
    (-2.271, 0.147, None),
    (2.592, 1.31, 1.53048),
    (1.985, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 1.190246, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7549809B2/example-1")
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
