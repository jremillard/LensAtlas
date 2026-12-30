"""Dyson lithography lens, same size, NA 0.16, field height 80 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.404656  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 10.8465  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.75598e-10, 4.73168e-16, 3.85739e-19, -5.12132e-24),
    10: (0.0, 3.75598e-10, 4.73168e-16, 3.85739e-19, -5.12132e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.619849),  # 1
    (INF, 72.5, 1.469617),
    (-162.62, 58.0, 1.606703),
    (-256.821, 3.0, None),
    (-243.113, 99.0, 1.550556),  # 5
    (-293.337, 826.654, None),
    (-1155.917, -826.654, "mirror"),
    (-293.337, -99.0, 1.550556),
    (-243.113, -3.0, None),
    (-256.821, -58.0, 1.606703),  # 10
    (-162.62, -72.5, 1.469617),
    (INF, -80.0, 1.619849),
    (INF, -10.8465, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6879383B2/table-3")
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
