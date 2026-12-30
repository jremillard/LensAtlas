"""Viewfinder with an eyepiece that tilts, relay lens, 0.5 times. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00027506, 1.3332e-05, 4.6573e-08),
    7: (0.0, 4.7362e-06, 1.0638e-08, 5.2301e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.8865, 2.0, 1.49241),  # 1
    (-9.4502, 9.3926, None),
    (6.765, 4.2733, 1.49241),
    (20.4194, 53.9642, None),
    (38.8016, 3.9065, 1.7859),  # 5
    (-10.8577, 1.3109, 1.84666),
    (-36.4315, 64.6192, None),
    (-27.5324, 3.0205, 1.49241),
    (-14.8418, 10.9056, None),
    (14.8752, 1.6234, 1.60311),  # 10
    (74.1481, 17.9529, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5557458A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["front"] = focal_length(build(ROWS[4:7], first=5))
print(json.dumps(out))
