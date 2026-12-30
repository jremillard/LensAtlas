"""Zoom lens, 5 elements, 7.51 to 21.62 mm, f/3.71 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9
    1: (16.38, 8.43),
    2: (5.92, 11.84),
    3: (1.0, 16.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000630733, 8.047e-05, -2.41468e-06, 2.49221e-08),
    3: (0.0, -0.000901978, 0.000135944, -4.48134e-06, 5.17594e-08),
    5: (-7.388, 0.00377081, -6.67603e-05, -2.2417e-05, 2.92987e-06),
    8: (-100.0, 0.00287287, 0.00039001, -9.58675e-05, 1.09405e-05),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.595, 0.7, 1.755),  # 1
        (13.016, 1.03, 1.63494),
        (100.0, d3, None),
        (INF, -0.4, None),
        (6.133, 2.0, 1.8061),  # 5
        (-8.787, 0.7, 1.84666),
        (18.518, 2.1, 1.497),
        (25.852, 0.74, None),
        (INF, d9, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.42, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630146B2/example-1")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
print(json.dumps(out))
