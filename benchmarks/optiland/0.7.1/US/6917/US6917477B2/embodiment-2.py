"""Fast two-group zoom lens for day and night cameras, 2.89-13.71 mm, f/1.38, embodiment 2. Optiland 0.7.1.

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
    1: (35.54, 4.6),
    2: (3.48, 18.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.5733, 1.9034e-05, 2.3758e-08, 7.2354e-09, -4.5433e-10),
    10: (0.7161, 0.00022112, -1.2411e-06, 5.0344e-08, -1.0831e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (25.31, 1.0, 1.816),  # 1
        (10.85, 1.87, None),
        (17.21, 0.9, 1.8348),
        (7.82, 4.65, None),
        (-22.36, 0.9, 1.71299),  # 5
        (42.97, 0.1, None),
        (19.1, 2.55, 1.84665),
        (-646.83, d8, None),
        (10.72, 3.76, 1.56867),
        (-44.54, 0.1, None),  # 10
        (19.59, 0.8, 1.84665),
        (9.18, 4.76, 1.56907),
        (-14.66, 0.1, None),
        (10.26, 0.8, 1.60562),
        (6.0, 2.0, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917477B2/embodiment-2")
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
