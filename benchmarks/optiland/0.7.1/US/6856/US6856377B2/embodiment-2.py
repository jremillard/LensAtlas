"""Relay from the field stop to the mask in a wafer stepper, 1.65x, 248 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 29.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.45803e-08, 1.17442e-12, 1.11309e-16, -9.08996e-21),
    13: (0.0, -5.36867e-10, -9.61133e-15, 2.90287e-18, -7.57484e-23),
    18: (0.0, 6.82176e-09, -1.99473e-13, 6.11477e-17, -2.97951e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.50839),  # 1
    (INF, 21.114186, None),
    (-59.96455, 55.894461, 1.50839),
    (-200.0, 0.1, None),
    (-271.69694, 72.376371, 1.50839),  # 5
    (-162.27854, 0.1, None),
    (-1660.39217, 68.798551, 1.50839),
    (-260.0, 20.0, None),
    (-1834.57325, 50.0, 1.50839),
    (-372.31842, 749.248818, None),  # 10
    (1769.86775, 43.951905, 1.50839),
    (-456.85638, 161.545765, None),
    (-257.4346, 67.144322, 1.50839),
    (-335.18262, 329.920123, None),
    (375.0, 47.091327, 1.50839),  # 15
    (2334.56712, 280.0, None),
    (INF, 24.068901, 1.50839),
    (-847.61554, 170.0, None),
    (INF, 6.645109, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6856377B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
