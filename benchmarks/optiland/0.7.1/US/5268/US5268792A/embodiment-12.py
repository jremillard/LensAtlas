"""Compact zoom lens for 35 mm film, f = 29 to 38.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (2.351, 15.657, 6.0),
    2: (0.963, 13.467, 15.066),
    3: (1.689, 14.601, 9.843),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -1.575e-05, -3.731e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-23.281, 1.0, 1.71615),  # 1
        (-77.986, 1.1, None),
        (-18.509, 1.0, 1.48914),
        (125.143, d4, None),
        (66.113, 1.933, 1.58563),  # 5
        (-19.864, 0.2, None),
        (13.664, 3.0, 1.51872),
        (-13.716, 2.5, 1.81265),
        (-32.071, 0.5, None),
        (INF, d10, None),  # 10
        (-7.949, 1.2, 1.49354),
        (-13.964, d12, None),
        (INF, 4.1, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-12")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
