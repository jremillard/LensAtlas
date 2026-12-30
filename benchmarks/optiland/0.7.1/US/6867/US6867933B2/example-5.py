"""Wide-angle lens for a digital camera that crops the picture, 5.31 mm, f/2, 100 degrees, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00103238, -2.30098e-06, 2.74998e-07, -2.21371e-09),
    2: (0.0, -0.0050017, 0.000171286, -6.47913e-06, 1.47945e-07),
    3: (0.0, 2.15515e-05, 4.95686e-05, -1.33385e-06, 2.68003e-08),
    9: (0.0, -0.013998, -0.000543951, -8.19861e-05, 7.0539e-07),
    10: (0.0, -0.00999308, 0.000297384, -4.42063e-05, 7.60229e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.795, 7.891, 1.493),  # 1
    (4.243, 5.201, None),
    (16.33, 1.228, 1.84666),
    (556.791, 3.692, None),
    (INF, 0.1, None),  # 5
    (6.101, 1.645, 1.7545),
    (-4.464, 1.0, 1.7985),
    (-73.509, 1.155, None),
    (-7.367, 1.458, 1.493),
    (-4.051, 3.0, None),  # 10
    (INF, 0.53, 1.5168),
    (INF, 0.3, None),
    (INF, 0.3, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-5")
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
