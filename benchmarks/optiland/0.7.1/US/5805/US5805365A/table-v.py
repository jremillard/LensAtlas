"""Lithography system of four mirrors, 13.4 nm, NA 0.085, table V. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 892.267  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.573293e-11, 1.372166e-15, -5.280091e-20, 1.324229e-24, -1.427363e-29),
    2: (0.0, -3.432741e-11, 6.857198e-15, -4.041393e-19, 2.096367e-23, -5.597392e-28),
    3: (0.0, 8.12047e-09, 3.007218e-13, -1.453594e-17, -4.467772e-20, 2.026248e-23),
    4: (0.0, 9.9642e-11, 4.21549e-15, -1.169804e-18, 1.860431e-22, -1.150032e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1355.429, -214.8231, "mirror"),  # 1
    (-15648.0, 275.7488, "mirror"),
    (388.9355, -405.38, "mirror"),
    (521.7809, 455.38, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805365A/table-v")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
