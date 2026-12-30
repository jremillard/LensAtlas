"""Projection lens, 8 elements, 11.061 mm, f/2.011. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.55  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (1.09448, -0.000878634, 0.00100159, -0.000105886, 3.06988e-06, 1.55509e-07, -3.86698e-09, -4.95579e-10, -6.53534e-12, 5.54636e-13, 6.91541e-14, 4.16933e-15, -1.51364e-16, -1.32836e-17, -5.2977e-19, 8.92389e-21, -1.68839e-21, 4.58578e-22, -1.46956e-23),
    2: (-100.0, -0.00120376, 0.00170343, -0.000243171, 1.62609e-05, 2.28363e-07, -7.88741e-08, -2.09364e-09, 2.87495e-10, 2.78596e-11, 1.83829e-12, -1.77922e-13, -2.96733e-14, -2.32779e-16, 6.11188e-17, 2.46593e-17, -5.88329e-19, -1.39215e-19, 6.13128e-21),
    14: (0.0, 0.0, -2.18999e-05, 0.0, 7.0329e-08, 0.0, -1.49424e-10, 0.0, -4.06354e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 2.39426e-05, 0.0, 2.26359e-08, 0.0, 7.38394e-11, 0.0, -7.55428e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-24.6, 3.412, 1.5365),  # 1
    (33.26, 4.94, None),
    (62.59, 1.5, 1.4875),
    (18.74, 19.922, None),
    (42.22, 3.09, 1.834),  # 5
    (-46.68, 0.50041, None),
    (INF, 12.19, None),
    (-307.14, 1.0, 1.5955),
    (15.05, 8.0, 1.497),
    (-12.26, 1.2, 1.7552),  # 10
    (-49.05, 0.2, None),
    (-59.52, 2.385, 1.4875),
    (-39.24, 0.2, None),
    (40.24, 6.461, 1.5365),
    (-20.04, 0.20019, None),  # 15
    (INF, 23.925, 1.5168),
    (INF, 5.00318, None),
    (INF, -0.003, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12443008B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 15, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
print(json.dumps(out))
