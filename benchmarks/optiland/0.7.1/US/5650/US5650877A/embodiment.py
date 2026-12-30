"""Projection lens for chip making with a half-silvered mirror, 193 nm, 10x, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 492.0402  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.4964e-07, -1.5511e-10, 5.5612e-14, -1.849e-16),
    11: (0.0, -6.4218e-10, -8.7217e-13, -8.7864e-16, 7.1696e-19),
    13: (0.0, -6.4218e-10, -8.7217e-13, -8.7864e-16, 7.1696e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.9574, 9.7738, 1.5603),  # 1
    (297.6566, 0.4, None),
    (49.2496, 8.0, 1.5603),
    (38.8156, 22.8357, None),
    (INF, 10.0, None),  # 5
    (INF, 5.0, 1.5603),
    (-6289.704, 16.158, None),
    (-37.1784, 9.0, 1.5603),
    (-43.959, 0.5, None),
    (-70.5974, 25.7923, 1.5603),  # 10
    (-71.16425, -25.7923, "mirror"),
    (-70.5974, 25.7923, "mirror"),
    (-71.16425, 2.5, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5650877A/embodiment")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
