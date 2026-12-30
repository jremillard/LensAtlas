"""Laser objective of two equal lenses, NA 0.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.66  # um
STOP = 1  # not given in the patent
EPD = 0.0067  # no value depends on it
DISTANCE = 1.02056  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -32.9875, -714.02, -5828.05, -3137500.0),
    3: (0.0, -32.9875, -714.02, -5828.05, -3137500.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.1511, 0.11, 1.723447),  # 1
    (INF, 0.029435, None),
    (0.1511, 0.11, 1.723447),
    (INF, 0.03, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075656A/embodiment-1")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
