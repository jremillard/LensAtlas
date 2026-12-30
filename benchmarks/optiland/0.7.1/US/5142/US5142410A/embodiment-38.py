"""Relay lens of an endoscope, 1:1, NA 0.1045, two rods and a lens between them. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 6.5574  # of the object

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.00044601, -3.9168e-07),
    4: (0.0, 0.0020557, -5.687e-05),
    5: (0.0, -0.0020557, 5.687e-05),
    6: (0.0, -0.00044601, 3.9168e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.1941, 31.0, 1.6968),  # 1
    (-5.2, 1.7869, 1.69895),
    (-8.4304, 8.1967, None),
    (-7.5, 4.918, 1.53256),
    (7.5, 8.1967, None),  # 5
    (8.4304, 1.7869, 1.69895),
    (5.2, 31.0, 1.6968),
    (-48.1941, 6.5574, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142410A/embodiment-38")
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
