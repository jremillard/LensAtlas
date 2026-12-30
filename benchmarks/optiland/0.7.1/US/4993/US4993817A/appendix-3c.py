"""Relay module for a rigid endoscope, each half of three parts cemented together, 1:1, F/3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 14.597  # of the object
OBJECT_INDEX = 1.807

ASPHERES = {  # surface: K, A4, A6
    1: (-0.645, 5.718e-06, 4.678e-10),
    2: (-0.645, -5.718e-06, -4.678e-10),
    4: (-0.645, 5.718e-06, 4.678e-10),
    5: (-0.645, -5.718e-06, -4.678e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-24.138, 171.71, 1.599),  # 1
    (24.138, 14.597, 1.807),
    (INF, 14.597, 1.807),
    (-24.138, 171.71, 1.599),
    (24.138, 14.597, 1.807),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4993817A/appendix-3c")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["bf"] = focus(lens)
print(json.dumps(out))
