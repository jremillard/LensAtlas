"""Projection lens, 6 elements, 46.945 mm, f/4.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 900.8693  # of the object

ASPHERES = {  # surface: K, A4, A6
    10: (-7.34176, 2.79222e-06, -2.28823e-10),
    11: (0.0, 2e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (107.766, 3.0, 1.58913),  # 1
    (32.103, 12.09, None),
    (-667.538, 3.0, 1.58913),
    (54.394, 40.88, None),
    (-205.716, 6.0, 1.76182),  # 5
    (-74.954, 73.93, None),
    (137.584, 2.5, 1.76182),
    (46.04, 8.0, 1.58913),
    (-77.527, 152.6, None),
    (56.608, 6.6, 1.49176),  # 10
    (INF, 9.858663, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278698A/embodiment-9")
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
out["img"] = focus(lens)
print(json.dumps(out))
