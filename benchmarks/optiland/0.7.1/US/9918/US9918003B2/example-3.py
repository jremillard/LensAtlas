"""Miniature camera lens, 6 elements, 5.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-15.1839, 0.000601752, 2.86999e-05),
    2: (1.9651, -0.000386322, -1.66133e-05),
    3: (22.761, -0.000892074, -0.000683728),
    4: (-7.29708, -0.00623057, -0.000169117),
    5: (-0.967598, -0.0076825, -0.00025746),
    6: (-4.96656, 0.000715623, 8.72707e-06),
    8: (-0.604476, -0.00154465, 0.000257992),
    9: (-1.00603, -0.00223851, -9.07492e-05),
    10: (-35.5816, 7.39878e-05, -0.000405799),
    11: (3.15494, -0.00545664, 4.2781e-05),
    12: (-10.9737, -0.00417651, 0.00030353),
    13: (-18.9271, 0.00328962, 0.000101426),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-278.039, 1.15, 1.6968),  # 1
    (6.0, 2.75, None),
    (-13.838, 1.55, 1.5924),
    (-4.335, 0.5, None),
    (5.392, 0.8, 1.80518),  # 5
    (3.393, 0.43, None),
    (INF, 1.56, None),
    (-20.462, 1.2, 1.64),
    (-3.385, 0.59, None),
    (11.995, 1.65, 1.5924),  # 10
    (-11.271, 1.37, None),
    (-9.279, 1.0, 1.84666),
    (9.946, 3.451054, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-3")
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
