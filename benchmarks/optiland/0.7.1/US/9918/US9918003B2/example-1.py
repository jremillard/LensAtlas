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
    1: (-86.1567, -0.00092223, 4.19663e-05),
    2: (-0.930223, 0.00719408, 0.000636185),
    3: (3.54414, 0.00281499, 0.000234019),
    4: (-3.53906, 0.00143935, 0.000107092),
    5: (3.15676, 0.00179932, -0.000965503),
    6: (49.6423, 0.00109416, -0.000797966),
    8: (-3.06847, -0.00015133, 0.000384651),
    9: (9.75797, -0.000328928, 0.000550566),
    10: (-11.0481, 0.000290917, 0.000526599),
    11: (17.265, -0.00408824, 0.000911055),
    12: (-73.5482, -0.0154275, 0.000385072),
    13: (7.43385, -0.0107701, 0.000492519),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.382, 1.3, 1.62041),  # 1
    (2.411, 2.67, None),
    (6.203, 1.4, 1.5924),
    (-11.433, 0.5, None),
    (-62.116, 0.8, 1.80518),  # 5
    (15.255, 0.1, None),
    (INF, 0.1, None),
    (6.018, 1.2, 1.64),
    (-12.756, 3.48, None),
    (9.928, 1.8, 1.5924),  # 10
    (-11.658, 0.5, None),
    (-28.136, 1.0, 1.84666),
    (8.934, 3.061437, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-1")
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
