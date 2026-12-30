"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.8402e-06, 1.6133e-09, -8.5006e-12, 1.3126e-14, -7.4024e-18),
    10: (0.0, -8.8302e-07, -2.4025e-10, -4.0093e-13, 4.6221e-17, 2.0072e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (41.301, 11.0, 1.60311),  # 1
    (94.505, 3.9, None),
    (200.102, 4.5, 1.4914),
    (252.52, 4.05, None),
    (-146.107, 4.5, 1.84666),  # 5
    (95.569, 5.0, None),
    (89.957, 13.16, 1.7885),
    (-69.319, 33.17, None),
    (-28.65, 5.09, 1.4914),
    (-71.531, 28.59748, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-14")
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
