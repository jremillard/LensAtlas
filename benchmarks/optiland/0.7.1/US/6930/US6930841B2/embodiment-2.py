"""Miniature camera lens, 3 elements, 3.9 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-6.2422, 0.0, -0.25359, 0.0, 0.13639, 0.0, 0.0091987, 0.0, 0.0059263),
    4: (-3.0855, 0.0, -0.18248, 0.0, 0.10853, 0.0, -0.063243, 0.0, 0.016721),
    5: (-9.7908, -0.00037537, 0.017103, -0.035433, 0.010342, 0.011794, -0.003443, -0.0032831, 0.0011883),
    6: (-10.2172, 0.043276, -0.13535, 0.026563, 0.037721, -0.014707, -0.0071996, 0.0058518, -0.001087),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.8488, 1.4, 1.755),  # 1
    (INF, 0.95, None),
    (-1.2963, 0.95, 1.50869),
    (-1.2674, 0.1, None),
    (2.3167, 0.9, 1.50869),  # 5
    (2.5822, 1.76, None),
    (INF, 0.7, 1.5168),
    (INF, 0.004453, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6930841B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
