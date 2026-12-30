"""Infrared lens with four plastic lenses, 4 elements, 3.61 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.92875, -0.0063721, 0.0076307, 0.0013404, -0.002069, 8.5302e-05, 8.8449e-05, 4.7436e-05),
    2: (-0.31648, -0.035334, -0.011912, 0.010021, -0.002783, -0.00058866, -9.2964e-05, 0.00024694),
    4: (-1.2265, -0.024142, -0.012338, -0.0052146, -0.0041831, 0.0016874, 0.00042839, 0.00028263),
    5: (2.8518, -0.0089309, -0.015229, -0.019173, 0.0070247, -0.0014204, 0.00053459, 0.00019863),
    6: (-41.253, -0.026597, 0.041108, -0.071291, 0.050861, -0.020662, 0.0036663, -0.00045144),
    7: (-1.1086, 0.089199, -0.060473, 0.027145, -0.0071344, 0.0016846, -0.00049462, 0.00010708),
    8: (-11.109, -0.051612, -0.0061204, 0.006346, 0.00049868, -0.00074596, 0.00014271, -8.7651e-06),
    9: (-6.1104, -0.026298, -0.013365, 0.009397, -0.0027589, 0.00041756, -3.0267e-05, 7.0273e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.794, 0.515, 1.6199),  # 1
    (2.187, 0.343, None),
    (INF, 0.039, None),
    (2.19, 0.512, 1.6199),
    (3.542, 0.973, None),  # 5
    (-2.538, 0.35, 1.6199),
    (-1.608, 0.038, None),
    (1.785, 0.536, 1.6199),
    (1.273, 0.965, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614605B2/embodiment-2")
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
