"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.5, 157.631 nm, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157631  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.61844e-11, 1.93771e-16, 8.38751e-22, 1.4613e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 34.0, 1.559262),  # 1
    (INF, 0.0, None),
    (INF, 47.5563, 1.559262),
    (-146.835, 4.9586, None),
    (-120.689, 77.8, 1.559262),  # 5
    (-163.592, 1.5, None),
    (-546.71, 38.0, 1.559262),
    (-403.614, 1.5, None),
    (-2316.156, 38.0, 1.559262),
    (-3758.411, 302.6851, None),  # 10
    (-545.373, -302.6851, "mirror"),
    (-3758.411, -38.0, 1.559262),
    (-2316.156, -1.5, None),
    (-403.614, -38.0, 1.559262),
    (-546.71, -1.5, None),  # 15
    (-163.592, -77.8, 1.559262),
    (-120.689, -4.9586, None),
    (-146.835, -47.5563, 1.559262),
    (INF, 0.0, None),
    (INF, -34.0, 1.559262),  # 20
    (INF, -4.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6863403B2/table-7")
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
