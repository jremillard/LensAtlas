"""Relay from the field stop to the mask in a wafer stepper, 1.5x, 193 nm. Optiland 0.7.1.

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
DISTANCE = 24.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.21139e-07, 1.70568e-11, -5.7567e-15, 3.60508e-19),
    6: (0.0, 1.65944e-08, -2.92836e-12, 4.88715e-17, 7.91354e-20),
    12: (0.0, 2.30189e-09, -6.23765e-15, 5.25144e-19, -1.14363e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.560289),  # 1
    (INF, 5.312634, None),
    (-236.97636, 13.0, 1.560289),
    (230.60587, 28.427249, None),
    (-128.33718, 41.0, 1.560289),  # 5
    (-144.30322, 38.671058, None),
    (-835.56243, 49.0, 1.560289),
    (-244.65574, 2.0, None),
    (600.0, 50.0, 1.560289),
    (-655.08071, 622.894601, None),  # 10
    (1612.55882, 46.0, 1.560289),
    (-549.24551, 734.69448, None),
    (335.88422, 47.0, 1.560289),
    (7562.75817, 365.0, None),
    (INF, 10.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6856377B2/embodiment-4")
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
