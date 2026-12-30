"""Lithography system of four mirrors, 14 nm, NA 0.08, table IV. Optiland 0.7.1.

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
DISTANCE = 892.55498  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.1069e-11, 1.3359e-15, -2.8081e-20, 2.7194e-25),
    2: (0.0, -1.0457e-10, 1.1621e-14, -5.8336e-19, 1.3643e-23),
    3: (0.0, 7.973e-09, 5.7211e-13, -3.326e-16, 1.1216e-19),
    4: (0.0, 1.0437e-10, 8.0181e-16, -1.1665e-20, -1.453e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1364.17153, -205.01032, "mirror"),  # 1
    (-21003.0, 275.74878, "mirror"),
    (387.13004, -405.3808, "mirror"),
    (521.7809, 455.3808, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805365A/table-iv")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
