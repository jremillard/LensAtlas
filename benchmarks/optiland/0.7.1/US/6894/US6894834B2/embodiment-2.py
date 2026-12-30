"""Extreme ultraviolet lens with 6 pierced mirrors, 100 times smaller, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it
DISTANCE = 1533.8845  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (4.236799, -2.34672e-10, 2.25315e-13),
    2: (0.031898, 1.71983e-16, 4.27637e-21),
    3: (381.118675, -2.25582e-12, -7.14313e-16),
    4: (0.414914, 1.39628e-13, -3.22627e-17),
    5: (-0.715112, -2.04954e-16, -6.04643e-22),
    6: (-1.171636, -1.34911e-15, 1.97533e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.393137, -447.4711, "mirror"),  # 1
    (464.27626, 558.0315, "mirror"),
    (-1311.5786, -60.5605, "mirror"),
    (117.75012, 376.0924, "mirror"),
    (-681.93752, -265.5321, "mirror"),  # 5
    (538.2392, 305.5553, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6894834B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
