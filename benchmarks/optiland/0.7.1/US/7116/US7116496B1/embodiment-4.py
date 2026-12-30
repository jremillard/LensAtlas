"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.07322e-09, -7.74626e-13, 1.55889e-17, -2.0435e-22, 4.46719e-26),
    5: (0.0, 4.82006e-09, -6.70469e-13, 1.29618e-17, -1.68338e-22, 3.68102e-26),
    9: (0.0, -6.97678e-14, 1.76001e-19, 3.69692e-24, -1.21709e-29, 0.0),
    13: (0.0, 4.82006e-09, -6.70469e-13, 1.29618e-17, -1.68338e-22, 3.68102e-26),
    14: (0.0, 6.07322e-09, -7.74626e-13, 1.55889e-17, -2.0435e-22, 4.46719e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.627429),  # 1
    (INF, 0.0, None),
    (INF, 57.0, 1.535742),
    (-167.605, 1.0, None),
    (-166.986, 166.0, 1.619289),  # 5
    (-331.766, 0.0, None),
    (-331.766, 88.0, 1.474541),
    (-376.002, 804.0009, None),
    (-1204.37, -804.0009, "mirror"),
    (-376.002, -88.0, 1.474541),  # 10
    (-331.766, 0.0, None),
    (-331.766, -166.0, 1.619289),
    (-166.986, -1.0, None),
    (-167.605, -57.0, 1.535742),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.627429),
    (INF, -4.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116496B1/embodiment-4")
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
