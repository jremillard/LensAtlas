"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 3.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.14297e-12, 1.5138e-17, 1.57864e-23, 5.81245e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.501436),  # 1
    (INF, 0.0, None),
    (INF, 43.9936, 1.501436),
    (-138.821, 6.2692, None),
    (-116.466, 77.8, 1.560289),  # 5
    (-158.824, 2.0521, None),
    (-1391.235, 38.0, 1.501436),
    (-457.136, 1.5, None),
    (-2126.796, 38.0, 1.560289),
    (5607.105, 304.8851, None),  # 10
    (-543.641, -304.8851, "mirror"),
    (5607.105, -38.0, 1.560289),
    (-2126.796, -1.5, None),
    (-457.136, -38.0, 1.501436),
    (-1391.235, -2.0521, None),  # 15
    (-158.824, -77.8, 1.560289),
    (-116.466, -6.2692, None),
    (-138.821, -43.9936, 1.501436),
    (INF, 0.0, None),
    (INF, -34.0, 1.501436),  # 20
    (INF, -3.5, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6863403B2/table-5")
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
