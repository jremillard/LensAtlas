"""Scanning confocal lens for an endoscope, NA 0.68, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4  # um
STOP = 1  # not given in the patent
EPD = 0.03  # no value depends on it
DISTANCE = 4.670625  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.637006, -0.0616966, 0.123589, -0.912655),
    2: (0.0, 1.64219, -5.70293, 9.99992),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.5517, 0.719068, 1.76425),  # 1
    (-1.2552, 0.142321, None),
    (-10.0, 0.3, 1.53033),
    (INF, 0.02, 1.34368),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6617570B2/embodiment-2")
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
