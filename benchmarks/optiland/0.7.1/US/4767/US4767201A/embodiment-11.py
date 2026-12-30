"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.0208874, 5.04143e-05, 0.0, -3.18772e-08, -1.31991e-09, -2.03248e-12, 2.46655e-13, 6.24844e-15, 1.12941e-16, 1.81086e-18),
    3: (-0.0249709, 0.00332366, 0.0, -6.76348e-07, -1.71935e-07, 3.60669e-09, 1.45611e-10, 3.31067e-12, 6.56682e-14, 1.26619e-15),
    8: (-1.11373, 0.000991453, -5.21808e-06, -5.26807e-06, -2.10519e-07, 7.66812e-10, 4.91284e-11, -1.09041e-11, -1.40019e-13, -7.26174e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.317, 8.33, 1.60311),  # 1
    (54.926, 3.24, None),
    (-53.996, 1.62, 1.84666),
    (93.997, 3.64, None),
    (72.903, 6.33, 1.62004),  # 5
    (-48.558, 21.79, None),
    (-17.232, 2.59, 1.51633),
    (-28.06, 45.88, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-11")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
