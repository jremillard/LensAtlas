"""Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.5747, 6.992e-06, 1.247e-09),
    5: (-0.5747, -6.992e-06, -1.247e-09),
    9: (-0.5747, 6.992e-06, 1.247e-09),
    12: (-0.5747, -6.992e-06, -1.247e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.331, 1.761),  # 1
    (-23.08, 3.0, 1.578),
    (117.954, 167.765, 1.723),
    (-117.954, 3.0, 1.578),
    (23.081, 12.331, 1.761),  # 5
    (INF, 1.0, None),
    (INF, 1.0, None),
    (INF, 12.331, 1.761),
    (-23.08, 3.0, 1.578),
    (117.954, 167.765, 1.723),  # 10
    (-117.954, 3.0, 1.578),
    (23.081, 12.331, 1.761),
    (INF, 1.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993817A/appendix-1l")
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
