"""Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.7 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d17, d23
    1: (5.2, 14.96, 7.075),
    2: (13.556, 7.086, 24.681),
    3: (21.22, 1.2, 50.868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 8.2474e-05, 2.9562e-07, 4.6595e-10, 1.9196e-11),
}  # fmt: skip


def rows(d5, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 1.58, 1.834),  # 1
        (23.49, 4.5, 1.53172),
        (-319.998, 0.2, None),
        (25.975, 4.4, 1.51112),
        (-109.465, d5, None),  # 5
        (INF, 1.2, None),
        (-20.917, 1.1, 1.72916),
        (46.812, 0.86, None),
        (-36.341, 1.04, 1.72916),
        (67.592, 0.23, None),  # 10
        (28.827, 3.0, 1.78472),
        (-24.287, 1.65, None),
        (40.494, 3.2, 1.56384),
        (-22.226, 0.83, None),
        (-16.009, 1.2, 1.80518),  # 15
        (30.462, 5.88, 1.6968),
        (-14.544, d17, None),
        (-57.572, 3.38, 1.78472),
        (-23.528, 0.4, None),
        (-34.802, 1.6, 1.7725),  # 20
        (-711.317, 4.8, None),
        (-18.184, 2.0, 1.7725),
        (-127.282, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5592334A/example-3")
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
