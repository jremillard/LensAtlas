"""Projection system with a curved mirror, 14 lenses, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.1  # no value depends on it

POSITIONS = {  # d20, d24, d30, d31
    1: (52.86, 13.31, 123.01, -342.29),
    2: (46.28, 18.98, 123.92, -275.0),
    3: (59.99, 6.99, 122.2, -442.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, 1.31295e-05, -1.04798e-08, 3.43862e-11, 1.22009e-13, -1.68883e-15, 6.8572e-18, -1.13908e-20, 3.25556e-24, 6.418e-27),
    4: (0.0, 2.062e-05, 1.35785e-08, -2.71281e-10, 2.93923e-12, -1.82216e-14, 6.83178e-17, -1.51871e-19, 1.82083e-22, -8.99391e-26),
    11: (1.80123, 3.82315e-05, -3.41529e-07, 4.58156e-09, -9.49302e-11, 1.50396e-12, -1.41019e-14, 7.5738e-17, -2.10422e-19, 2.62837e-22),
    12: (0.0, 5.34073e-05, -1.86081e-07, 8.44515e-09, -2.24707e-10, 4.18426e-12, -4.82521e-14, 3.4465e-16, -1.41155e-18, 2.64923e-21),
    23: (0.0, -1.59319e-05, -6.35804e-09, 2.90244e-10, -1.15222e-12, 2.37192e-15, -2.95223e-18, 2.23261e-21, -9.46012e-25, 1.71942e-28),
    24: (0.0, -1.61442e-05, -2.55922e-08, 3.18101e-10, -9.72244e-13, 1.62914e-15, -1.68315e-18, 1.06917e-21, -3.83709e-25, 5.95007e-29),
    25: (0.0, 3.64853e-05, -1.29127e-07, 2.91035e-10, -3.74826e-13, 2.62556e-16, -6.64277e-20, -3.20684e-23, 2.62999e-26, -5.24341e-30),
    26: (0.0, -1.40866e-05, 9.4703e-08, -3.60727e-10, 7.78206e-13, -1.06725e-15, 9.37353e-19, -5.08126e-22, 1.54584e-25, -2.0188e-29),
    27: (0.0, -2.65752e-05, 9.62917e-08, -1.49945e-10, 1.31916e-13, -5.50909e-17, -1.49823e-20, 2.77978e-23, -1.07469e-26, 1.2629e-30),
    28: (0.0, 2.06308e-06, -1.39861e-08, -2.72118e-11, 2.39131e-13, -4.66966e-16, 4.40842e-19, -2.27226e-22, 6.19308e-26, -7.03858e-30),
    31: (-0.964609, -7.93484e-08, 2.73356e-10, -1.88194e-13, 6.96689e-17, -1.61579e-20, 2.39261e-24, -2.20895e-28, 1.16225e-32, -2.67335e-37),
}  # fmt: skip


def rows(d20, d24, d30, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 31.06, 1.5163),  # 1
        (INF, 0.0, None),
        (58.49, 10.072, 1.5533),
        (-29.84, 0.1, None),
        (24.86, 13.836, 1.497),  # 5
        (-33.43, 1.5, 1.90366),
        (19.99, 0.1, None),
        (16.41, 6.253, 1.497),
        (4597.35, 1.686, 1.92286),
        (31.27, 0.205, None),  # 10
        (26.18, 2.757, 1.69304),
        (57.32, 0.799, None),
        (45.81, 3.0, 1.9027),
        (24.79, 7.615, 1.86966),
        (-45.66, -1.13, None),  # 15
        (INF, 5.132, None),
        (195.8, 3.998, 1.7725),
        (23.01, 2.357, None),
        (-3098.68, 6.954, 1.5927),
        (-40.6, d20, None),  # 20
        (INF, -25.0, None),
        (INF, 25.0, None),
        (-495.78, 6.195, 1.53113),
        (-205.29, d24, None),
        (-52.08, 5.459, 1.53113),  # 25
        (79.72, 3.567, None),
        (830.74, 4.69, 1.53113),
        (493.23, 8.303, None),
        (-121.76, 3.0, 1.79999),
        (346.02, d30, None),  # 30
        (-60.04, d31, "mirror"),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12235465B2/example-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
