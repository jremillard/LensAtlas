"""Scanning confocal lens for an endoscope, NA 0.75, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4  # um
STOP = 1  # not given in the patent
EPD = 0.027  # no value depends on it
DISTANCE = 4.644261  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.971934, 0.103053, 0.466166, -2.6175),
    2: (0.0, 1.45293, -5.31206, 7.67565),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.54882, 0.643184, 1.85593),  # 1
    (-1.2552, 0.110668, None),
    (-10.0, 0.3, 1.53033),
    (INF, 0.012612, 1.34368),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6617570B2/embodiment-1")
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
