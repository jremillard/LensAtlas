"""Reproduction lens, 3 elements, 24.98 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.567  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.6942, -0.00046457, 0.00012285, -1.2893e-05, 0.0),
    5: (0.0, -0.0020256, 8.8731e-05, -1.4103e-05, 3.3033e-07),
    6: (0.0, -0.00064211, -4.2292e-06, 3.5026e-08, -6.5725e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.563, 3.93, 1.60311),  # 1
    (-25.879, 2.25, 1.68893),
    (9.317, 0.9, None),
    (INF, 2.15, None),
    (-26.03, 4.5, 1.49176),  # 5
    (-23.303, 13.7373, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677798A/embodiment-15")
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
