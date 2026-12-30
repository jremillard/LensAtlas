"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2727, -0.03214, -0.4508, 1.958, -3.208, -9.317, 34.72, -34.3, 9.604, 2.944),
    4: (5.162, 0.008159, -0.3715, 3.332, -12.55, -0.5437, 54.92, 13.66, -30.19, -327.1),
    5: (-59.12, -0.5306, 0.3984, -6.034, 8.841, 14.41, -59.82, -29.28, -78.29, -239.5),
    8: (-1000000000.0, 0.09274, -0.1122, 0.04582, 0.0001185, -0.008306, -0.001119, 0.001209, 0.0002501, -9.719e-05),
    9: (-8.778, 0.1192, -0.02713, -0.003607, 0.001162, 0.0006475, -0.0001449, 0.0, 0.0, 0.0),
    12: (-1000000000.0, 0.1888, -0.3226, 0.1552, -0.01717, -0.00506, 0.0004677, 0.0002489, 2.7e-05, -1.611e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.950136325, 0.35, 1.5251),  # 1
    (INF, 0.388782488, 1.601102),
    (INF, 0.08, 1.5834),
    (5.0, 0.428910966, None),
    (-4.520770562, 0.196960441, 1.5834),  # 5
    (INF, 0.816127106, 1.601102),
    (INF, 0.204194509, 1.5834),
    (-58.30360867, 0.175085968, None),
    (-1.773265987, 0.05, 1.5834),
    (INF, 0.3, 1.601102),  # 10
    (INF, 0.13, 1.5834),
    (7.175290689, 0.058060125, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000037B2/table-25")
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
