"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.001, -0.015, 0.019, -0.017, 0.0),
    2: (0.0, -0.049, 0.136, -0.16, 0.052, 0.0),
    3: (0.0, -0.176, 0.351, -0.358, 0.147, -0.009),
    4: (0.0, -0.19, 0.294, -0.241, 0.087, 0.0),
    5: (0.0, -0.097, 0.045, -0.004, -0.013, 0.0),
    6: (0.0, -0.033, 0.041, -0.021, 0.001, 0.0),
    7: (0.0, -0.018, -0.001, 0.002, 0.001, 0.0),
    8: (0.0, -0.025, 0.003, -0.001, 0.0, 0.0),
    9: (-7.32, -0.047, 0.05, -0.033, 0.012, -0.002),
    10: (-3.645, -0.096, 0.063, -0.033, 0.011, -0.001),
    11: (0.0, -0.041, -0.003, 0.004, -0.001, 0.0),
    12: (-6.137, -0.043, 0.009, -0.002, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.945, 0.712, 1.546),  # 1
    (-11.133, 0.108, None),
    (5.393, 0.313, 1.639),
    (1.796, 0.355, None),
    (-192.752, 0.395, 1.5465),  # 5
    (-5.285, 0.115, None),
    (-5.196, 0.315, 1.5465),
    (-15.612, 0.323, None),
    (-2.895, 0.866, 1.5465),
    (-0.92, 0.1, None),  # 10
    (8.644, 0.575, 1.5465),
    (1.007, 0.355, None),
    (INF, 0.3, 1.517),
    (INF, 0.85, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146385B2/embodiment-3")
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
