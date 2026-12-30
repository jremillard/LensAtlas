"""Lithography system of six mirrors, 13.4 nm, NA 0.25, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 571.360799  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.57792e-10, 3.3782e-15, 1.92267e-20, 1.3845e-23, -1.30398e-27),
    2: (0.0, -1.2058e-10, -3.48526e-15, -7.27992e-20, -1.09166e-24, 1.02773e-29),
    3: (0.0, -2.52549e-12, 4.59863e-14, -4.08832e-18, 7.35791e-22, -6.10556e-26),
    4: (0.0, -2.54088e-11, 1.074e-16, -3.68172e-21, 4.78919e-26, -2.69303e-31),
    5: (0.0, 7.80133e-09, 3.4276e-14, -2.19165e-18, -3.56267e-22, 3.27541e-26),
    6: (0.0, 1.66825e-10, 1.26597e-15, 8.21011e-21, 1.09536e-25, -7.00172e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2075.00938, -388.171957, "mirror"),  # 1
    (675.69513, 388.271957, "mirror"),
    (285.88109, -353.558017, "mirror"),
    (635.18525, 933.029984, "mirror"),
    (851.89756, -365.631792, "mirror"),  # 5
    (466.29182, 395.631792, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188513B1/embodiment-1")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
