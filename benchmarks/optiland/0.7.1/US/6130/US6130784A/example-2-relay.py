"""Relay lens of a head-worn display, 1:1, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2.12  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.8574, -7.2354e-05, -4.0366e-07, 0.0, 0.0),
    2: (-6.5437, -0.00024067, 1.5677e-06, 0.0, 0.0),
    4: (-2.9752, 2.9769e-05, -1.0828e-07, 1.0167e-10, 4.4215e-12),
    5: (804.49, 8.0968e-05, 1.0529e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.7, 24.38, 1.5254),  # 1
    (-8.44, 6.0, None),
    (INF, -7.25, "mirror"),
    (-11.47, -4.99, 1.6914),
    (634.7, -11.39, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6130784A/example-2-relay")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
