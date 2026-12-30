"""Fast two-group zoom lens for day and night cameras, 2.56-12.08 mm, f/1.36, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.13  # no value depends on it

POSITIONS = {  # d8, d17
    1: (32.9, 4.21),
    2: (4.24, 18.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.2471, 4.1001e-05, 1.0856e-06, 2.2189e-08, -8.0602e-10),
    10: (0.7027, 0.00028103, 1.5442e-07, 3.9607e-08, -1.3615e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (16.27, 1.0, 1.7725),  # 1
        (8.57, 4.4, None),
        (18.14, 0.9, 1.755),
        (7.53, 4.12, None),
        (-24.55, 0.9, 1.71299),  # 5
        (18.63, 0.58, None),
        (15.89, 2.44, 1.84665),
        (339.19, d8, None),
        (10.06, 3.76, 1.56867),
        (-30.75, 0.1, None),  # 10
        (18.32, 0.8, 1.80609),
        (7.15, 5.5, 1.497),
        (-12.18, 0.1, None),
        (11.25, 1.29, 1.80517),
        (6.93, 2.0, None),  # 15
        (INF, 4.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917477B2/embodiment-4")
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
