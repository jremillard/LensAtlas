"""Reproduction lens, 6 elements, 20.373 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000194444, 1.90265e-06, 3.57879e-08, 1.19522e-10),
    3: (0.0, 0.000925694, -6.94114e-06, 4.51781e-06, -3.80294e-07),
    5: (0.0, -0.000799162, -9.18788e-05, 1.31807e-05, -2.01982e-06),
    10: (0.0, 9.42068e-05, -6.93578e-07, 3.73858e-09, -9.48401e-12),
    12: (0.0, -4.42217e-05, -1.55545e-08, 6.03535e-11, -1.49961e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.899, 3.114, 1.69661),  # 1
    (42.428, 1.5, 1.85504),
    (10.714, 1.448, None),
    (INF, 0.131, None),
    (-18.208, 2.79, 1.69417),  # 5
    (-12.864, 0.1, None),
    (-21.737, 4.079, 1.62033),
    (-6.052, 6.151, None),
    (-8.7, 1.5, 1.69417),
    (-47.557, 7.971, None),  # 10
    (-189.311, 1.577, 1.53088),
    (74.483, 2.4436, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8854701B2/embodiment-1")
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
