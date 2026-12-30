"""Relay lens of a rigid endoscope, 8 lenses, NA 0.12. Optiland 0.7.1.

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
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -6.32197e-06, -1.03462e-07, -1.28546e-09),
    8: (0.0, 6.32197e-06, 1.03462e-07, 1.28546e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.434, 34.48, 1.69895),  # 1
    (-1100.269, 3.29, None),
    (28.333, 4.67, 1.497),
    (-7.71, 6.0, 1.6485),
    (-24.085, 0.8, 1.63387),  # 5
    (-21.22, 2.52, None),
    (INF, 2.52, None),
    (21.22, 0.8, 1.63387),
    (24.085, 6.0, 1.6485),
    (7.71, 4.67, 1.497),  # 10
    (-28.333, 3.29, None),
    (1100.269, 34.48, 1.69895),
    (-24.434, 5.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079588B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
