"""Wide-angle lens for a digital camera that crops the picture, 5.31 mm, f/1.8, 100 degrees, example 4. Optiland 0.7.1.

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
    1: (0.0, -0.00107155, -1.34506e-05, 6.30511e-07, -5.27525e-09),
    2: (0.0, -0.00276477, -8.5862e-05, 1.06786e-05, -4.4956e-07),
    10: (0.0, -0.0156071, 0.00232751, -0.000251642, 1.34181e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.67, 5.811, 1.493),  # 1
    (4.378, 6.583, None),
    (17.799, 3.259, 1.81774),
    (-11.576, 0.305, None),
    (INF, 0.1, None),  # 5
    (5.339, 2.627, 1.66132),
    (-6.489, 1.0, 1.81004),
    (7.866, 2.194, None),
    (4.092, 1.68, 1.493),
    (6.14, 0.64, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-4")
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
