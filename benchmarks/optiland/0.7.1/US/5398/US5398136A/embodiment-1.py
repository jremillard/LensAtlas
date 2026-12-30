"""Camera lens, 5 elements, 24.3 mm, f/3.62. Optiland 0.7.1.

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
    6: (10.053, 0.00062583, 2.5669e-05, -2.7096e-07, 1.6181e-08, -2.8044e-13),
    9: (1.1464, 1.9285e-05, -5.8527e-06, 1.3369e-07, -2.0682e-09, -6.0702e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.76, 0.8, 1.67339),  # 1
    (24.698, 0.1, None),
    (7.753, 3.1, 1.801),
    (-103.911, 0.5, None),
    (85.119, 1.0, 1.64769),  # 5
    (23.151, 1.0, None),
    (INF, 2.6, None),
    (-124.403, 2.5, 1.801),
    (-17.443, 4.6, None),
    (-7.407, 1.8, 1.57616),  # 10
    (-23.877, 8.974964, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398136A/embodiment-1")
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
