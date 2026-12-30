"""Zoom lens, 16 elements, 11.201 to 22.496 mm, f/3.58 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d8, d21, d23, d27
    1: (29.163, 1.5, 6.089, 14.772805),
    2: (12.072, 2.842, 4.747, 18.376131),
    3: (3.783, 3.919, 3.67, 22.112129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 9.254e-05, -3.2062e-07, -2.3017e-10, 4.3215e-12, -7.6867e-15),
    4: (0.0, 7.9203e-05, -6.0332e-08, -5.6795e-09, 3.2575e-11, -6.5361e-14),
    20: (0.0, -0.00012127, -1.8754e-07, 5.2217e-10, -1.8724e-10, 0.0),
    21: (0.0, 7.6251e-05, -4.9484e-07, 2.3225e-09, -1.6792e-10, 0.0),
}  # fmt: skip


def rows(d8, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (69.496, 2.3, 1.7725),  # 1
        (18.142, 5.772, None),
        (37.036, 1.7, 1.8086),
        (16.409, 10.053, None),
        (23.813, 8.628, 1.68893),  # 5
        (-50.005, 1.006, None),
        (-43.191, 1.3, 1.83481),
        (46.096, d8, None),
        (INF, 2.236, None),
        (20.264, 4.313, 1.74077),  # 10
        (-9.259, 0.01, 1.514),
        (-9.259, 0.6, 1.8061),
        (32.787, 0.743, None),
        (16.106, 3.711, 1.497),
        (-14.427, 0.998, None),  # 15
        (-13.046, 0.6, 1.7552),
        (29.111, 0.01, 1.514),
        (29.111, 2.226, 1.497),
        (-67.197, 0.233, None),
        (19.629, 4.021, 1.58313),  # 20
        (-14.029, d21, None),
        (35.149, 0.7, 1.8042),
        (11.966, d23, None),
        (93.067, 4.938, 1.76182),
        (-10.101, 0.01, 1.514),  # 25
        (-10.101, 0.9, 1.91082),
        (88.389, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019620B2/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
