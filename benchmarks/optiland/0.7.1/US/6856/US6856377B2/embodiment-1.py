"""Relay from the field stop to the mask in a wafer stepper, 1.5x, 193 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 25.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.70927e-08, 4.43278e-12, -3.43354e-16, 3.46932e-20),
    12: (0.0, 1.43095e-09, -3.39535e-15, 2.71042e-19, -7.8496e-24),
    14: (0.0, -2.47493e-09, -3.07173e-14, 3.75792e-19, -1.64443e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.560289),  # 1
    (INF, 29.375557, None),
    (-63.87177, 31.1102, 1.560289),
    (-160.61224, 12.657986, None),
    (-175.0, 55.0, 1.560289),  # 5
    (-152.07942, 1.0, None),
    (-430.32581, 55.0, 1.560289),
    (-222.28946, 2.0, None),
    (1712.61401, 51.0, 1.560289),
    (-350.0, 801.57103, None),  # 10
    (550.0, 46.0, 1.560289),
    (-2983.73036, 282.830771, None),
    (INF, 262.454464, None),
    (317.739, 47.0, 1.560289),
    (2257.2316, 365.0, None),  # 15
    (INF, 10.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6856377B2/embodiment-1")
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
