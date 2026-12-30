"""Relay lens of an endoscope, 1:1, NA 0.12, two cemented rods. Optiland 0.7.1.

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
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -4.147e-05, 6.8457e-07),
    4: (0.0, 4.147e-05, -6.8457e-07),
    5: (0.0, -4.147e-05, 6.8457e-07),
    8: (0.0, 4.147e-05, -6.8457e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.4506, 10.0, 1.788),  # 1
    (-11.0064, 20.0, 1.5927),
    (11.0064, 10.0, 1.788),
    (-43.4506, 10.0, None),
    (43.4506, 10.0, 1.788),  # 5
    (-11.0064, 20.0, 1.5927),
    (11.0064, 10.0, 1.788),
    (-43.4506, 5.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142410A/embodiment-17")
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
