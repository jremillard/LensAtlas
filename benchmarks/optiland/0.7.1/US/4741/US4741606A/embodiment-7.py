"""Optical disc lens, 3 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.87  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 1.86067  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.20542, 0.047882, -0.086333, -0.043779),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.532, 0.409, 1.78866),  # 1
    (-1.489, 0.659, None),
    (31.805, 0.341, 1.7),
    (-1.648, 0.114, None),
    (1.275, 0.341, 1.78866),  # 5
    (3.327, 0.5, None),
    (INF, 0.273, 1.56923),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4741606A/embodiment-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
