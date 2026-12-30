"""Fast two-group zoom lens for day and night cameras, 2.79-13.17 mm, f/1.37, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

POSITIONS = {  # d8, d17
    1: (34.58, 4.3),
    2: (3.61, 17.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.29736, 3.6802e-05, 1.064e-06, 2.3457e-08, -8.057e-10),
    10: (0.6984, 0.00030163, 7.0767e-08, 4.058e-08, -1.2889e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (23.04, 1.0, 1.7725),  # 1
        (9.26, 2.37, None),
        (13.94, 0.9, 1.755),
        (8.0, 4.78, None),
        (-25.39, 0.9, 1.71299),  # 5
        (20.12, 0.59, None),
        (17.25, 2.64, 1.84665),
        (1107.4, d8, None),
        (9.87, 3.76, 1.56867),
        (-27.77, 0.1, None),  # 10
        (19.11, 0.8, 1.80609),
        (7.42, 5.12, 1.497),
        (-12.13, 0.1, None),
        (11.21, 1.1, 1.80517),
        (6.63, 2.0, None),  # 15
        (INF, 4.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917477B2/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
