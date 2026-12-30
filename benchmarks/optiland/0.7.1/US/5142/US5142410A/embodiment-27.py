"""Relay lens of an endoscope, 1:1, NA 0.0968, two rods and a lens between them. Optiland 0.7.1.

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
DISTANCE = 6.5574  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.00036493, 2.355e-06),
    3: (0.0, 0.0025458, -4.2112e-05),
    4: (0.0, -0.0025458, 4.2112e-05),
    5: (0.0, -0.00036493, -2.355e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-23.0136, 27.0, 1.64),  # 1
    (-7.7793, 13.9836, None),
    (-7.0, 4.918, 1.53172),
    (7.0, 13.9836, None),
    (7.7793, 27.0, 1.64),  # 5
    (23.0136, 6.5574, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142410A/embodiment-27")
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
out["image"] = focus(lens)
print(json.dumps(out))
