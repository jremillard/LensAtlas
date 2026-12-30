"""Scanning confocal objective with two mirrors for an endoscope, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.0087  # no value depends on it
DISTANCE = 1.5318  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6285, -0.55146, -0.40968, -0.38277, 0.57275, 0.13536, -0.10221, -0.20457),
    4: (-0.6285, -0.55146, -0.40968, -0.38277, 0.57275, 0.13536, -0.10221, -0.20457),
    5: (0.0067, 0.032057, -0.07271, -0.062886, 0.0036925, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9862, -1.5318, "mirror"),  # 1
    (INF, 1.5318, "mirror"),
    (INF, 0.0, None),
    (0.9862, 0.7, 1.51462),
    (-0.8255506, 1.131, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6057952A/example-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
