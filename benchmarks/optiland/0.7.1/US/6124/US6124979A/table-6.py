"""Wide projection lens for a liquid crystal television, 21.8 mm, F/1.4, table 6. Optiland 0.7.1.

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
    1: (12.39664, 9.6932918e-06, -5.8600449e-09, 3.5467193e-12, -1.1651675e-15),
    2: (1.4927969, 8.5512047e-06, -4.0863171e-09, -1.1881694e-12, 7.6277011e-16),
    18: (61.316223, -1.4110056e-05, 9.727426e-09, 9.5959612e-13, -2.6249327e-15),
    19: (-0.35597545, 3.6251358e-06, 9.1730215e-09, -6.9305013e-12, 2.5503857e-15),
    20: (0.77164775, 3.6585247e-05, -4.5280469e-08, 4.7434931e-11, -3.0699276e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (86.767, 5.2205, None),
    (44.193, 3.0, 1.51877),
    (21.182, 23.562, None),
    (29.789, 3.0, 1.51877),  # 5
    (20.1, 9.6232, None),
    (-48.552, 3.0, 1.51877),
    (660.11, 1.1913, None),
    (43.164, 6.2, 1.8553),
    (-500.0, 1.518, None),  # 10
    (2500.0, 5.4, 1.83945),
    (-44.783, 7.9898, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 17.0, 1.69988),
    (-37.021, 5.0202, None),  # 15
    (51.145, 17.5, 1.62293),
    (-150.0, 6.1451, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 12.065, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (INF, 12.6, 1.44712),
    (INF, 1.1, 1.53994),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124979A/table-6")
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
