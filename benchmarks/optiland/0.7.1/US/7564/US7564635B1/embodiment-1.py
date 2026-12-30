"""Miniature camera lens, 3 elements, 2.62 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.181882, 0.0860233, -0.0150472, 0.47595, 0.0, 0.0),
    3: (36.0023, 0.00525618, -0.502195, 2.79215, -7.90842, 0.0),
    4: (-0.610384, 0.400551, 0.47588, -1.4356, 8.16882, -8.56322),
    5: (-0.924869, -0.0663351, 0.230581, 0.525284, 0.546476, -0.842492),
    6: (-7.88241, -0.103925, 0.0966128, -0.0434932, 0.00144641, 0.00180807),
    7: (-6.45929, -0.187211, 0.110788, -0.0433451, 0.00610503, -0.000348397),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.097, None),  # 1
    (1.15742, 0.324, 1.544),
    (3.4287, 0.845, None),
    (-0.54216, 0.3, 1.544),
    (-0.63719, 0.05, None),  # 5
    (1.3683, 0.625, 1.544),
    (1.45676, 0.25, None),
    (INF, 0.3, 1.517),
    (INF, 0.05, None),
    (INF, 0.4, 1.517),  # 10
    (INF, 0.407, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7564635B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
print(json.dumps(out))
