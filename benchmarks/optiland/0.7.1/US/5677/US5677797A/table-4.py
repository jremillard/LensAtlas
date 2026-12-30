"""Magnifier with relay for a head-worn display, 15.0006 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.0807e-05, -2.3962e-07, -9.2108e-10, 6.76e-12, 1.9246e-14, -1.074e-16),
    5: (0.0, -4.6999e-06, 5.0834e-09, 2.259e-12, -1.9168e-15, -6.2665e-18, 5.0428e-21),
    7: (-3.0, -3.5892e-05, -8.0915e-07, 1.8016e-08, 7.6667e-11, -1.463e-12, -4.9539e-15),
    8: (0.0, 2.951e-05, -5.9812e-07, 5.4454e-09, 1.1894e-10, 1.5439e-12, -3.0445e-14),
    9: (0.0, -2.6302e-06, -6.6902e-08, 1.7895e-09, -7.8375e-12, -3.3252e-14, 6.0713e-15),
    10: (4.9135, -0.00051905, 2.4229e-06, 2.053e-08, -9.5891e-11, -3.8615e-12, 2.8041e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 20.0, None),  # 1
    (-71.5278, 8.0, 1.49354),
    (-21.1064, 56.57085, None),
    (138.2575, 15.0, 1.49354),
    (-45.8961, 99.64487, None),  # 5
    (16.4768, 11.0, 1.49354),
    (-12.1404, 0.2, None),
    (-15.168, 2.0, 1.59495),
    (789.5538, 18.28585, None),
    (33.4153, 6.0, 1.59495),  # 10
    (-19.4447, 8.28784, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677797A/table-4")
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
