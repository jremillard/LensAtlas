"""Wafer-level camera lens, 6 layers. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.760089, 0.121872, 0.073816, 0.116174, 0.140321, 0.0, 0.0),
    3: (52.16469, -0.049867, 0.193086, -0.402285, 0.195662, 0.0, 0.0),
    5: (0.0, -0.536059, 0.246046, -3.222015, -7.360828, 64.9565, -150.003),
    7: (0.0, -0.065606, -0.048009, 0.059765, -0.047822, 0.017815, -0.002672),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.865061498, 0.243921129, 1.472),  # 1
    (INF, 0.7, 1.516),
    (INF, 0.110772828, 1.596),
    (4.237668711, 0.298735586, None),
    (-2.223361317, 0.15, 1.596),  # 5
    (INF, 0.8, 1.516),
    (INF, 0.38502141, 1.596),
    (11.70118589, 0.15, None),
    (INF, 0.3, 1.52),
    (INF, 0.282353304, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8279535B2/embodiment-2")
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
            material=IdealMaterial(index) if index else "air",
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


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
