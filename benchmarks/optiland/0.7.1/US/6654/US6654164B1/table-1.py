"""Lithography lens with two concave mirrors and a small flat mirror for 193 nm, NA 0.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 30.875  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.3970695, -2.6020123e-10, -5.0990706e-16, 1.6336221e-20, -3.0639961e-25, 7.5079931e-30),
    10: (-0.3447434, 2.6702455e-12, -2.3265643e-16, -1.4316566e-20, 3.8030308e-25, -5.0351442e-30),
    19: (0.0, -1.4138791e-10, 3.3135025e-13, -1.9295018e-16, 5.8356675e-20, -6.0006468e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (368.2845, 18.525, 1.55),  # 1
    (-1242.249, 14.82, None),
    (105.3077, 18.525, 1.55),
    (95.271, 24.0, None),
    (-193.5764, 18.525, 1.55),  # 5
    (-297.8511, 819.5419, None),
    (INF, 147.58, None),
    (-497.8865, -322.6028, "mirror"),
    (INF, 323.1437, "mirror"),
    (-478.3385, -323.1437, "mirror"),  # 10
    (INF, -137.0957, None),
    (-286.1025, -17.29, 1.55),
    (-5762.304, -1.1115, None),
    (-148.028, -13.2727, 1.55),
    (-193.7651, -1.231, None),  # 15
    (-138.6282, -32.6773, 1.55),
    (-211.4544, -19.76, None),
    (428.6247, -23.9077, 1.55),
    (603.1213, -7.41, None),
    (146.6552, -11.115, 1.55),  # 20
    (156.9977, -2.7341, None),
    (-287.1838, -22.3328, 1.55),
    (471.6131, -0.6175, None),
    (-101.1013, -21.7, 1.55),
    (-141.732, -0.6175, None),  # 25
    (-132.0143, -21.7, 1.55),
    (INF, -4.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6654164B1/table-1")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
