"""Miniature camera lens, 4 elements, 4.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.20971, 0.0023654, 0.0031037, 0.0),
    2: (4.878, 0.0032966, -0.015751, 0.0),
    4: (-1.4015, -0.036868, -0.0056464, -0.067915),
    5: (-2.4168, 0.037716, -0.012219, 0.0),
    6: (10.107, 0.030421, -0.0092829, 0.0),
    7: (-2.5874, -0.016234, 0.0029518, 0.0),
    8: (-3.5486e+19, 0.00046389, -1.55e-05, 0.0),
    9: (-593180000.0, -0.0049294, -0.0014313, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.78, 1.01, 1.6779),  # 1
    (3.57, 0.21, None),
    (INF, 0.43, None),
    (-1.72, 0.5, 1.5839),
    (-2.24, 0.1, None),  # 5
    (-4.4, 0.78, 1.5091),
    (-2.87, 0.1, None),
    (300.0, 1.63, 1.5091),
    (-84.94, 1.38, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092172B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
