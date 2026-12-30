"""Wide-angle lens for a digital camera that crops the picture, 4.62 mm, f/2, 110 degrees, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00326213, -0.000200416, 1.22278e-05, -2.41038e-07),
    2: (0.0, -0.00634284, -0.000323844, 4.44018e-05, -2.067e-06),
    11: (0.0, -0.00699119, 0.000732953, -0.00014984, 1.28862e-06),
    12: (0.0, -0.0211291, 0.00298869, -0.000477587, 2.47983e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.392, 1.836, 1.493),  # 1
    (3.994, 1.805, None),
    (-12.901, 2.412, 1.74102),
    (4.563, 1.126, None),
    (6.512, 3.0, 1.84966),  # 5
    (-10.038, 1.58, None),
    (INF, 0.1, None),
    (5.32, 1.715, 1.71126),
    (-3.606, 1.0, 1.84671),
    (157.235, 2.145, None),  # 10
    (4.262, 1.682, 1.493),
    (4.913, 0.8, None),
    (INF, 0.3, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-7")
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
