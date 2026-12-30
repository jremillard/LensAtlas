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
    3: (0.0, -2.8122e-06, 7.1317e-10, -6.3952e-12, 1.1011e-14, -6.8127e-18),
    9: (0.0, 6.9426e-07, -1.7404e-09, 1.365e-11, -2.2094e-14, 1.8473e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.77, 11.0, 1.60311),  # 1
    (96.63, 3.9, None),
    (250.0, 4.5, 1.4914),
    (250.0, 3.84, None),
    (-162.346, 4.5, 1.84666),  # 5
    (96.341, 6.08, None),
    (87.598, 13.2, 1.7885),
    (-68.705, 33.25, None),
    (-28.924, 5.06, 1.4914),
    (-73.932, 30.01417, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-12")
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
