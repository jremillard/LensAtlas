"""Solid immersion mirror lens for optical discs, NA 1.5, with a small lens in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 1  # not given in the patent
EPD = 0.021  # no value depends on it
DISTANCE = 2.44882  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.119192, 0.000163133, 2.75907e-05, 1.47e-06, 1.27e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.51452),  # 1
    (INF, 0.2, None),
    (152.93265, 0.2, 1.77666),
    (-4.30933, 0.35, None),
    (-0.67, 1.1842, 1.8007),  # 5
    (INF, -1.5158, "mirror"),
    (2.5308, 1.5158, "mirror"),
    (INF, 0.0003, 1.5612),
    (INF, 0.29367, 1.8007),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6256154B1/table-3")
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
out["f_glass"] = None  # this program cannot calculate it
out["track"] = None  # this program cannot calculate it
out["na"] = None  # this program cannot calculate it
print(json.dumps(out))
