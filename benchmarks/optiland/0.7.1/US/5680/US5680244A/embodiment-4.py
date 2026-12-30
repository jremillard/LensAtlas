"""Laser scanning lens, 3 elements, 341 mm line. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -306.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.382e-10, -5.633e-10, 6.934e-12, -1.296e-14),
    6: (0.0, 6.164e-08, 1.898e-12, 8.303e-16, -1.44e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-73.341, 10.0, 1.51118),  # 1
    (-84.919, 8.0, None),
    (-172.433, 10.0, 1.51118),
    (255.312, 40.0, None),
    (191.484, 24.0, 1.78571),  # 5
    (-1952.019, 440.684, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5680244A/embodiment-4")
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
out["bf"] = focus(lens)
out["h"] = None  # this program cannot calculate it
print(json.dumps(out))
