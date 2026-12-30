"""Lens in the form of a ball with a negative lens in front, 190 degrees, for relay lenses behind it. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.2516, -1.768e-06, 2.772e-08, -5.207e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.993, 3.892, 1.6483),  # 1
    (21.551, 0.01, 1.56),
    (21.541, 1.563, 1.6324),
    (5.914, 3.0, None),
    (2.723, 1.571, 1.7291),  # 5
    (1.152, 0.01, 1.56),
    (1.142, 2.284, 1.6073),
    (-1.142, 0.01, 1.56),
    (-1.152, 1.523, 1.6889),
    (-2.675, 0.913, None),  # 10
    (-3.588, 1.0, 1.8023),
    (-4.954, 1.311, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10185134B2/table-5")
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
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
