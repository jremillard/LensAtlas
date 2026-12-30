"""Zoom lens, 11 elements, 36.2 to 77.246 mm, f/2.88 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (4.3397, 12.0965, 5.998),
    2: (11.6867, 1.0, 44.472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (47.44974864, 5.733419e-05, 1.39805571e-07, 1.115031642e-09, 7.610090765e-13),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-21.379, 2.0, 1.84666),  # 1
        (-32.461, 0.1, None),
        (-202.664, 2.78, 1.56907),
        (-24.58, d4, None),
        (-28.782, 0.8, 1.61272),  # 5
        (10.106, 4.82, 1.81474),
        (159.131, 0.97, None),
        (-42.734, 3.24, 1.8061),
        (-158.911, 0.15, None),
        (175.836, 3.69, 1.56384),  # 10
        (-25.101, 1.31, None),
        (INF, 5.12, 1.56907),
        (-11.857, 1.0, 1.84666),
        (-19.101, d14, None),
        (-124.396, 2.31, 1.84666),  # 15
        (-36.704, 0.12, None),
        (-83.295, 1.2, 1.77225),
        (43.278, 8.72, None),
        (-17.456, 1.2, 1.64),
        (-46.384, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-3")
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
