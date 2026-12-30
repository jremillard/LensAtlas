"""Relay lens of an endoscope, 1:1, NA 0.09, two cemented rods. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, -4.8644e-05, -1.0653e-06),
    5: (0.0, 4.8644e-05, 1.0653e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.8453, 2.0, 1.717),  # 1
    (-7.8618, 37.0, 1.62004),
    (-5.1547, 2.0, 1.7552),
    (-13.5968, 8.0, None),
    (13.5968, 2.0, 1.7552),  # 5
    (5.1547, 37.0, 1.62004),
    (7.8618, 2.0, 1.717),
    (-32.8453, 5.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142410A/embodiment-6")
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
