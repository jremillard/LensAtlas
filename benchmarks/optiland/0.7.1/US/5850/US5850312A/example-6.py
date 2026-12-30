"""Zoom lens, 5 elements, 29 to 67.7 mm, f/4.69 to 8.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (2.3, 11.84, 6.44374),
    2: (1.9, 5.87, 22.710513),
    3: (3.2, 2.44, 44.505991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.4151e-06, 6.8851e-07, -4.8859e-09, 0.0),
    3: (40.0051, -0.00013598, -2.1459e-06, 1.6093e-08, -2.4295e-10),
    5: (0.0, 1.3462e-05, 2.4192e-07, -7.5276e-10, 0.0),
    8: (-6.3465, -0.00013278, -3.7666e-07, 1.3005e-08, -1.5651e-10),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-19.041, 2.0, 1.49241),  # 1
        (-20.148, d2, None),
        (-96.773, 5.85, 1.7552),
        (47.554, 7.39, 1.58913),
        (-11.445, 1.0, None),  # 5
        (INF, d6, None),
        (-37.285, 2.4, 1.6398),
        (-21.383, 4.58, None),
        (-10.774, 1.8, 1.7865),
        (-75.132, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-6")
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
out["bf_3"] = focus(lens)
print(json.dumps(out))
