"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.35, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.545  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.100062, 9.5148507e-06, -5.5517724e-09, 2.6105671e-12, -9.5084573e-16),
    2: (3.530663, 9.4269508e-06, -5.1512821e-09, -9.4842623e-13, 5.6889401e-16),
    18: (-63.095383, -1.9257495e-05, 1.1970556e-08, 7.759628e-12, -9.611232e-15),
    19: (0.6470599, 8.946924e-06, 1.230832e-08, -1.3320458e-11, 1.1259568e-14),
    20: (1.5147657, 5.08002e-05, -6.9219197e-08, 5.3315907e-11, -2.1057202e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (83.094, 13.427, None),
    (71.1, 3.0, 1.51877),
    (25.86, 9.0, None),
    (35.14, 3.0, 1.51877),  # 5
    (20.5, 14.604, None),
    (-79.136, 2.7, 1.51877),
    (500.0, 0.7176, None),
    (43.0, 5.7, 1.8553),
    (-1000.0, 1.309, None),  # 10
    (2500.27, 4.9, 1.83945),
    (-49.917, 9.431, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-37.0, 6.114, None),  # 15
    (48.6, 17.5, 1.62293),
    (-100.0, 8.989, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 8.795, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (INF, 3.24, 1.44712),
    (INF, 0.9, 1.51877),
    (INF, 5.5, 1.44712),
    (INF, 4.1, 1.46624),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124979A/table-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
