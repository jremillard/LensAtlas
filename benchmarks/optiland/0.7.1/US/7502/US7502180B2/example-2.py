"""Fisheye lens, 5 elements, 1.229 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-4.617, -0.000949294, 0.00114267, 0.0001563, -2.55739e-05),
    11: (-0.7362, 0.0059748, 0.000706325, -0.000170964, 5.4516e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.343, 1.0, 1.883),  # 1
    (1.782, 2.66, None),
    (-4.389, 3.0, 1.92286),
    (-4.012, 1.5, None),
    (INF, 0.25, None),  # 5
    (7.081, 1.2, 1.51633),
    (-2.463, 0.2, None),
    (-2.538, 1.0, 1.92286),
    (-158.015, 0.2, None),
    (3.505, 2.8, 1.52542),  # 10
    (-2.393, 0.2, None),
    (INF, 2.5, 1.54771),
    (INF, 0.5, None),
    (INF, 0.5, 1.51633),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7502180B2/example-2")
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
out["f1_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))
