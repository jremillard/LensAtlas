"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 3. Optiland 0.7.1.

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
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.58962e-11, 1.98197e-16, 8.56012e-22, 1.50805e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.560289),  # 1
    (INF, 0.0, None),
    (INF, 43.9936, 1.560289),
    (-137.305, 4.3078, None),
    (-116.108, 77.8, 1.560289),  # 5
    (-161.314, 1.5, None),
    (-481.652, 38.0, 1.560289),
    (-395.742, 1.5002, None),
    (-1012.08, 38.0, 1.560289),
    (-1266.111, 306.8983, None),  # 10
    (-544.016, -306.8983, "mirror"),
    (-1266.111, -38.0, 1.560289),
    (-1012.08, -1.5002, None),
    (-395.742, -38.0, 1.560289),
    (-481.652, -1.5, None),  # 15
    (-161.314, -77.8, 1.560289),
    (-116.108, -4.3078, None),
    (-137.305, -43.9936, 1.560289),
    (INF, 0.0, None),
    (INF, -34.0, 1.560289),  # 20
    (INF, -4.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6863403B2/table-3")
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
