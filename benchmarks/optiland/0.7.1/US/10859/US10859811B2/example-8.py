"""Relay lens of a rigid endoscope, 8 lenses, NA 0.125. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.6672  # of the object

ASPHERES = {  # surface: K, A4
    4: (2.1601, -0.012021),
    10: (2.1601, 0.012021),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8459, 3.3078, 1.88815),  # 1
    (-6.4323, 1.1905, 1.72538),
    (1.7657, 0.6553, None),
    (3.5464, 0.9993, 1.51825),
    (1.5741, 3.169, 1.49846),  # 5
    (-3.0729, 0.0948, None),
    (INF, 0.0948, None),
    (3.0729, 3.169, 1.49846),
    (-1.5741, 0.9993, 1.51825),
    (-3.5464, 0.6553, None),  # 10
    (-1.7657, 1.1905, 1.72538),
    (6.4323, 3.3078, 1.88815),
    (-3.8459, 1.6672, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10859811B2/example-8")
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
out["TL"] = None  # this program cannot calculate it
print(json.dumps(out))
