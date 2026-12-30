"""Wide-angle lens, 5 elements, 0.955 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-90.0, 0.032078, -0.0086737, 0.00050947, 0.00022766, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (-0.037431, 0.1155, -0.15271, 0.21083, -0.18102, 0.082815, -0.018832, 0.0016342),
    8: (-4.6439, -0.03014, 0.035109, -0.10336, 0.1743, -0.15125, 0.057395, -0.0083677),
    9: (-0.68018, -0.22182, -0.14676, 0.38488, -0.84103, 0.96251, -0.60045, 0.1352),
    10: (-0.68018, -0.22182, -0.14676, 0.38488, -0.84103, 0.96251, -0.60045, 0.1352),
    11: (-1.5826, 0.031419, -0.063135, 0.15606, -0.17839, 0.10371, -0.028589, 0.0031232),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -7.965, None),  # 1
    (12.342, 1.0, 1.6886),
    (2.905, 2.252, None),
    (-6.921, 0.7, 1.544),
    (1.731, 2.178, None),  # 5
    (3.433, 1.639, 1.8986),
    (-9.208, 0.121, None),
    (3.223, 0.7, 1.6613),
    (0.658, 0.0, None),
    (0.658, 1.561, 1.544),  # 10
    (-2.137, 0.5, None),
    (INF, 0.4, 1.5233),
    (INF, 0.3, None),
    (INF, 0.4, 1.5168),
    (INF, 0.659, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12313823B2/embodiment-3")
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
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
