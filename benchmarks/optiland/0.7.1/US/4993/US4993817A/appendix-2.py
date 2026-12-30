"""Relay module for a rigid endoscope, each half of five parts cemented, flat ends, 1:1, F/3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 14.312  # of the object
OBJECT_INDEX = 1.761

ASPHERES = {  # surface: K, A4, A6
    1: (-0.5748, 6.755e-06, 1.104e-09),
    4: (-0.5748, -6.755e-06, -1.104e-09),
    6: (-0.5748, 6.755e-06, 1.104e-09),
    9: (-0.5748, -6.755e-06, -1.104e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-23.358, 3.0, 1.578),  # 1
    (102.675, 165.773, 1.723),
    (-102.675, 3.0, 1.578),
    (23.358, 14.312, 1.761),
    (INF, 14.312, 1.761),  # 5
    (-23.358, 3.0, 1.578),
    (102.675, 165.773, 1.723),
    (-102.675, 3.0, 1.578),
    (23.358, 14.312, 1.761),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4993817A/appendix-2")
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
