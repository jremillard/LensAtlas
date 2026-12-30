"""Zoom lens, 4 elements, 28.97 to 77.49 mm, f/6.8 to 9.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (10.567, 7.99),
    2: (5.048, 25.63),
    3: (1.7, 54.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00021415, 1.0454e-05, -3.043e-07, 4.2687e-09),
    2: (0.0, -4.4582e-05, 1.1987e-05, -3.0619e-07, 5.166e-09),
    6: (0.0, 1.9217e-05, 3.1493e-07, 7.2253e-09, -1.6193e-10),
    7: (3.0955, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-19.617, 1.66, 1.844),  # 1
        (-36.42629, 1.736, None),
        (66.447, 5.892, 1.552),
        (-10.541, 1.327, None),
        (INF, d5, None),  # 5
        (-73.47485, 3.517, 1.59),
        (-17.21929, 2.412, None),
        (-8.995, 1.254, 1.804),
        (-99.5818, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5602676A/table-1")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
print(json.dumps(out))
