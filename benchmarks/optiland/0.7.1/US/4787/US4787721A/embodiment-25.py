"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.6988e-07, -1.5558e-10, -4.7817e-13, 1.5233e-16, -2.3448e-19),
    9: (0.0, 1.3183e-06, -8.398e-09, 3.1417e-11, -4.8687e-14, 3.2846e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.0, 6.0, 1.4914),  # 1
    (65.0, 1.5, None),
    (59.312, 10.8, 1.7725),
    (169.543, 4.86, None),
    (-143.328, 5.01, 1.75),  # 5
    (128.529, 12.0, None),
    (85.412, 9.71, 1.6968),
    (-87.301, 35.18, None),
    (-28.887, 5.0, 1.4914),
    (-64.086, 29.15954, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-25")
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
