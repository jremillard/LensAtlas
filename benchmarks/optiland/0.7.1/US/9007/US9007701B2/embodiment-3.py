"""Miniature camera lens, 3 elements, 1.66 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.0842228, -0.262728, -4.72747, 18.7816, -31.6355, -6.88757, 0.0),
    2: (0.0, 0.0700402, -3.45663, 18.5837, -173.359, 2.91267e-05, 0.0, 0.0),
    4: (-1.0, 0.0260715, 0.700224, -19.0459, 95.6824, 2.91238e-05, 0.0, 0.0),
    5: (-1.0, -0.507009, 2.84436, -15.4971, 32.8485, -25.7895, -0.760273, 0.0),
    7: (-16.6531, 0.0691948, -1.63434, 1.91143, 11.7809, -50.0173, -10.4396, 162.333),
    8: (-1.0, -1.6273, 4.74313, -11.93, 17.5139, -13.9605, 6.03024, 3.0288),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.70125, 0.25, 1.64),  # 1
    (0.43196, 0.243, None),
    (INF, 0.002, None),
    (2.01121, 0.927, 1.544),
    (-0.58908, -0.115, None),  # 5
    (INF, 0.155, None),
    (1.06303, 0.25, 1.64),
    (0.59744, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.389, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9007701B2/embodiment-3")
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
