"""Zoom lens, 10 elements, 7.1 to 20.8 mm, f/2.7 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (24.97, 2.0, 8.66),
    2: (10.12, 21.19, 4.32),
    3: (3.0, 29.98, 2.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -5.61271e-05, -7.37943e-07, 2.53758e-09, -6.47395e-11, -6.86746e-13),
    16: (0.0, -0.000341486, 5.4877e-07, 3.09023e-07, -2.70005e-09, 0.0),
    17: (0.0, -9.61879e-05, 2.88638e-06, 1.20886e-07, 5.26196e-10, 0.0),
    20: (0.0, 1.16564e-06, -1.44263e-06, 1.24399e-07, -3.05317e-09, 4.43934e-11),
    21: (0.0, 0.000150538, -2.16088e-06, 1.75255e-07, -4.64734e-09, 6.48892e-11),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (44.146, 0.8, 1.6935),  # 1
        (9.819, 3.8, None),
        (INF, 14.3, 1.84666),
        (INF, 1.05, None),
        (-44.758, 0.8, 1.6968),  # 5
        (15.482, 0.01, 1.514),
        (15.482, 3.33, 1.834),
        (-77.604, d8, None),
        (INF, 0.0, None),
        (14.309, 1.67, 1.72916),  # 10
        (56.703, 1.89, None),
        (18.564, 2.18, 1.6968),
        (-37.513, 0.01, 1.514),
        (-37.513, 0.6, 1.72825),
        (15.758, 2.55, None),  # 15
        (-11.052, 1.8, 1.53048),
        (-9.215, d17, None),
        (-11.544, 0.8, 1.62004),
        (-38.3, 0.1, None),
        (22.361, 4.05, 1.53048),  # 20
        (-11.643, d21, None),
        (7921.062, 1.2, 1.72916),
        (48.388, 1.27, None),
        (INF, 1.74, 1.54426),
        (INF, 1.28, None),  # 25
        (INF, 0.68, 1.5168),
        (INF, 1.1, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7239460B2/embodiment-1")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
