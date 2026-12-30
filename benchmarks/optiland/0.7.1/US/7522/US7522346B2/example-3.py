"""Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.1 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d13, d15, d19
    1: (1.0, 10.752, 2.179, 1.453, 0.749213),
    2: (3.596, 3.53, 7.261, 0.996, 0.748523),
    3: (1.0, 0.969, 12.815, 0.6, 0.746226),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00044053024, -4.5582866e-05, 5.6807258e-06, -2.1748168e-07),
    6: (0.0, -0.0019077667, -4.5431102e-05, -1.7609821e-06, -2.6911785e-09),
    13: (0.0, 0.0024256912, 0.00013113475, -1.9935678e-06, 2.0427432e-06),
    14: (0.0, -0.00076241384, -4.5684352e-05, 7.4367662e-06, 1.739583e-07),
    15: (0.0, 0.0016617833, -9.7370809e-05, 8.3998804e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (4101.218, 0.7, 1.78589),  # 1
        (19.552, 0.9, None),
        (INF, 8.0, 1.84666),
        (INF, d4, None),
        (56.521, 0.8, 1.57501),  # 5
        (4.357, 1.021, None),
        (7.895, 1.6, 1.84666),
        (21.921, d8, None),
        (INF, 0.65, None),
        (5.274, 4.755, 1.7545),  # 10
        (-9.977, 0.01, 1.514),
        (-9.977, 0.8, 1.84666),
        (15.094, d13, None),
        (-25.0, 3.2, 1.5251),
        (-5.767, d15, None),  # 15
        (10.099, 0.983, 1.70055),
        (6.767, 0.948, None),
        (INF, 1.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522346B2/example-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
