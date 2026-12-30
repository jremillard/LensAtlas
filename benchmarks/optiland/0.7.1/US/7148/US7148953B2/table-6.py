"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.18, table 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4047  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 7.8384  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.53792e-11, -1.91471e-15, 1.37211e-19, -2.85379e-24),
    10: (0.0, 4.53792e-11, -1.91471e-15, 1.37211e-19, -2.85379e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.619842),  # 1
    (INF, 0.0, None),
    (INF, 88.7335, 1.469613),
    (-149.388, 0.0, None),
    (-149.388, 67.01, 1.590643),  # 5
    (-187.024, 0.0, None),
    (-187.024, 96.0, 1.550548),
    (-325.747, 860.4965, None),
    (-1201.595, -860.4965, "mirror"),
    (-325.747, -96.0, 1.550548),  # 10
    (-187.024, 0.0, None),
    (-187.024, -67.01, 1.590643),
    (-149.388, 0.0, None),
    (-149.388, -88.7335, 1.469613),
    (INF, 0.0, None),  # 15
    (INF, -80.0, 1.619842),
    (INF, -7.8384, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7148953B2/table-6")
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
