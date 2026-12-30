"""Zoom lens, 5 elements, 5.486 to 9.223 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (5.133, 0.431, 0.5),
    2: (2.201, 3.363, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.0, -0.00650884, 0.00095877, -6.57142e-05, -9.37298e-08, 1.84416e-07),
    2: (-15.604, 0.0189365, -0.00659529, 0.00185936, -0.000276315, 1.6612e-05),
    6: (10.0, -0.0410924, -0.000870482, 0.0106907, -0.0101026, 0.00290921),
    7: (-10.0, -0.00267435, -0.000428714, 0.00397223, -0.00191713, 0.000313116),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (15.17, 0.6, 1.53),  # 1
        (4.184, d2, None),
        (2.7, 2.6, 1.714),
        (-4.896, 0.4, 1.806),
        (-16.37, 0.4, None),  # 5
        (-5.145, 0.6, 1.586),
        (4.029, d7, None),
        (39.38, 1.672, 1.517),
        (-5.329, 2.23, None),
        (INF, 0.3, 1.517),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046453B1/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
