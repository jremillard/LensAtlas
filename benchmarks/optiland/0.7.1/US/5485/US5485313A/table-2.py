"""Zoom lens for an instant camera, 78-120 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (42.077, 3.535, 117.108),
    2: (27.491, 7.33, 127.98),
    3: (21.588, 9.956, 131.154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.2383e-06, -5.9305e-09, 5.5323e-12, 7.34e-15, 7.2597e-19, -2.7735e-20),
    3: (-1.0, -7.2431e-06, -4.4641e-08, 2.0719e-10, -3.8373e-13, -1.0862e-14, 4.6448e-17),
    4: (0.0, 5.4039e-06, -1.5831e-07, 1.6836e-09, -3.2557e-12, -9.9817e-14, 5.6546e-16),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (879.6939, 2.5, 1.48914),  # 1
        (26.2774, d2, None),
        (33.6184, 18.53512, 1.49354),
        (-31.4526, d4, None),
        (51.6391, 1.24499, 1.76858),  # 5
        (26.2562, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5485313A/table-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
