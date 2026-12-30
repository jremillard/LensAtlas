"""Camera lens, 5 elements, 24.3 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (14.017, 0.00018997, 5.9954e-05, -3.2146e-06, 1.7821e-08, 2.9365e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.897, 0.9, 1.67339),  # 1
    (22.902, 0.3, None),
    (9.018, 2.4, 1.8042),
    (-31.542, 0.5, None),
    (21.724, 1.6, 1.84666),  # 5
    (23.711, 1.4, None),
    (INF, 2.2, None),
    (-7.931, 1.5, 1.801),
    (-6.908, 4.0, None),
    (-6.1, 1.2, 1.67339),  # 10
    (-9.977, 12.405065, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398136A/embodiment-5")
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
