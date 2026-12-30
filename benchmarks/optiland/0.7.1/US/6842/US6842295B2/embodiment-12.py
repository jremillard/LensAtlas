"""Miniature camera lens, 2 elements, 3.572 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-7.34586, 0.0, -0.013235, 0.0, -0.0485461, 0.0, -0.0143777, 0.0, 0.01723241),
    2: (-2.37158, 0.0, -0.121929, 0.0, 0.0413986, 0.0, -0.0192022, 0.0, 0.000799612),
    3: (-0.118429, -0.0415232, 0.00227878, -0.116759, 0.00486423, 0.0503724, -0.0256065, 0.0, 0.0),
    4: (-0.439053, 0.0114966, -0.0455428, -0.0639583, 0.00687192, 0.0252552, -0.00954638, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.5044, 1.51876, 1.510812),  # 1
    (-4.4454, 0.91525, None),
    (1.8389, 1.20089, 1.588198),
    (1.5846, 1.435, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6842295B2/embodiment-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
