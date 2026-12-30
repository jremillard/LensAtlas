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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.73802e-08, 2.9546e-12, -1.16621e-16, 4.34687e-22, 0.0),
    12: (0.0, 1.4389e-09, 2.83663e-14, -1.80112e-18, 4.52456e-23, -1.7136e-28),
    16: (0.0, 5.24949e-09, 1.69937e-13, -1.63315e-18, 5.55397e-24, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.50839),  # 1
    (INF, 21.124917, None),
    (-59.9433, 50.810073, 1.50839),
    (-200.0, 1.8565, None),
    (-219.38541, 65.295175, 1.50839),  # 5
    (-157.05786, 2.026166, None),
    (-1400.0, 59.425234, 1.50839),
    (-260.0, 20.0, None),
    (-2500.0, 50.0, 1.50839),
    (-307.27793, 806.350295, None),  # 10
    (2731.17878, 43.951905, 1.50839),
    (-563.58811, 519.354282, None),
    (375.0, 47.091327, 1.50839),
    (1738.57272, 280.0, None),
    (INF, 24.068901, 1.50839),  # 15
    (-862.97805, 170.0, None),
    (INF, 6.645109, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6856377B2/embodiment-3")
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
