"""Fisheye lens, 5 elements, 1.48 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-11.6715, 0.0131766, -0.00356204, 0.0001563, 3.28622e-05),
    11: (0.8832, 0.0014234, 0.00180518, -0.000480072, 4.08437e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.652, 1.0, 1.834),  # 1
    (2.945, 3.84, None),
    (-4.9, 5.0, 1.84666),
    (-7.2, 7.29, None),
    (INF, 2.16, None),  # 5
    (3.023, 2.41, 1.51633),
    (-5.915, 0.75, None),
    (-2.749, 1.0, 1.84666),
    (23.874, 0.2, None),
    (3.881, 1.55, 1.52542),  # 10
    (-4.097, 0.73, None),
    (INF, 2.5, 1.54771),
    (INF, 0.5, None),
    (INF, 0.5, 1.51633),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7502180B2/example-3")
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
out["f1_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))
