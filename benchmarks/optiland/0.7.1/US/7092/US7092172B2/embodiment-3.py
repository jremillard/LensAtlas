"""Miniature camera lens, 4 elements, 4.5 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.18093, 0.0045318, 0.0041201, 0.0),
    2: (3.9847, 0.00095441, -0.028751, 0.0),
    4: (-0.44472, -0.071775, 0.07104, -0.16964),
    5: (-0.74056, 0.010694, 0.041614, 0.0),
    6: (22.912, 0.013407, -0.0014085, 0.0),
    7: (3.1891, -0.017929, 0.0023492, 0.0),
    8: (-3.5486e+19, 0.0015087, -0.00014407, 0.0),
    9: (-593180000.0, -0.0010964, -0.00066442, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.63, 0.97, 1.6779),  # 1
    (2.86, 0.2, None),
    (INF, 0.52, None),
    (-1.05, 0.5, 1.5839),
    (-1.26, 0.1, None),  # 5
    (-19.08, 1.09, 1.5091),
    (-6.5, 0.1, None),
    (300.0, 1.91, 1.5091),
    (-20.64, 0.79, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092172B2/embodiment-3")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
