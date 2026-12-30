"""Zoom lens, 25 elements, 8.75 to 127 mm, f/1.72 to 2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d9, d18, d21, d41
    1: (0.7767, 40.1399, 7.2725, 1.23),
    2: (30.3742, 6.465, 11.35, 1.23),
    3: (39.8224, 4.5761, 3.7906, 1.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.9534e-07, 2.1461e-11, -1.7069e-14),
    15: (0.0, -3.8567e-05, 4.7754e-08, -1.2011e-09),
}  # fmt: skip


def rows(d9, d18, d21, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-322.788, 1.9, 1.80518),  # 1
        (159.626, 1.8, None),
        (142.178, 0.03, 1.49521),
        (142.178, 10.9, 1.43875),
        (-145.284, 7.16, None),  # 5
        (90.253, 9.5, 1.59319),
        (-276.046, 0.1, None),
        (47.986, 7.55, 1.59319),
        (143.5, d9, None),
        (127.397, 0.9, 1.90265),  # 10
        (11.766, 5.2, None),
        (-54.11, 2.7, 1.86074),
        (-21.171, 0.9, 1.7481),
        (30.955, 0.3, 1.49521),
        (30.955, 0.1, None),  # 15
        (24.513, 6.1, 1.6175),
        (-15.672, 1.0, 1.84042),
        (-57.371, d18, None),
        (-25.48, 0.9, 1.80411),
        (48.765, 2.6, 1.86074),  # 20
        (-191.637, d21, None),
        (-65.937, 2.95, 1.4645),
        (-30.749, 0.1, None),
        (63.117, 4.1, 1.4645),
        (-115.594, 0.1, None),  # 25
        (57.813, 7.1, 1.4645),
        (-37.21, 1.2, 1.86994),
        (-83.331, 36.88, None),
        (37.021, 6.4, 1.4645),
        (-55.587, 0.7, None),  # 30
        (-76.62, 1.0, 1.86994),
        (28.748, 6.9, 1.4645),
        (-52.949, 0.1, None),
        (154.781, 5.5, 1.50137),
        (-26.926, 1.0, 1.84042),  # 35
        (-91.574, 0.1, None),
        (29.882, 4.6, 1.4645),
        (-506.119, 10.0, None),
        (INF, 30.0, 1.60342),
        (INF, 16.2, 1.5168),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579172A/table-11")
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
