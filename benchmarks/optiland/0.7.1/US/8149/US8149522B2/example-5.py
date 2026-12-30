"""Zoom lens, 11 elements, 5.03145 to 48.55455 mm, f/3.2977 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d4, d10, d16, d18
    1: (1.52575, 0.3, 15.15265, 2.14592, 4.87239),
    2: (3.01418, 9.31116, 8.06604, 11.832, 3.6798),
    3: (8.09243, 18.89949, 1.60189, 15.37393, 2.98258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.0019, 6.6587e-05, -1.4631e-07, -7.0727e-10, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.9735e-05, 7.2638e-09, -6.1037e-10, 5.8071e-12, -3.1435e-14, 0.0, 0.0),
    5: (0.0, -0.00013722, -6.9646e-07, 2.6011e-08, -1.7846e-10, 0.0, 0.0, 0.0),
    6: (0.0, 3.442e-05, 5.1962e-07, 1.015e-07, -1.7486e-08, 0.0, 0.0, 0.0),
    9: (0.0, 3.8937e-05, 4.5643e-06, -6.1898e-07, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -0.00033805, -6.0043e-06, 3.722e-07, -8.3222e-09, 1.7372e-10, 0.0, 0.0),
    12: (0.0, -0.00040524, 0.00028173, -0.00010638, 2.0319e-05, -1.3076e-06, 0.0, 0.0),
    13: (0.0, 0.0014922, 0.00054981, -0.00024848, 6.0864e-05, -4.9867e-06, 0.0, 0.0),
    17: (0.0, -5.4259e-05, 1.4335e-06, 0.0, 0.0, 1.5648e-10, 0.0, 0.0),
    18: (0.0, 0.0, 0.0, 0.0, 3.163e-09, 0.0, 0.0, 1.2162e-13),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (32.1823, 4.0, 1.72916),  # 1
        (-30.0672, 0.2, 1.5254),
        (-27.191, 0.1, 1.63387),
        (-189.2244, d4, None),
        (106.0775, 0.8, 1.85135),  # 5
        (6.6325, 2.7747, None),
        (-85.5588, 1.7176, 1.94595),
        (-12.708, 0.5, 1.63419),
        (-12.388, 0.7, 1.7432),
        (52.0855, d10, None),  # 10
        (INF, 0.0, None),
        (4.4523, 2.4809, 1.59201),
        (-32.3767, 0.101, None),
        (7.979, 1.473, 1.497),
        (-9.9862, 0.42, 1.62004),  # 15
        (3.413, d16, None),
        (22.1548, 2.326, 1.53071),
        (-13.4393, d18, None),
        (INF, 0.4, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.2099, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8149522B2/example-5")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=39.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
