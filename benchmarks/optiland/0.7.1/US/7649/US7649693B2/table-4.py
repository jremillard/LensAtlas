"""Zoom lens, 14 elements, 14.42 to 68.25 mm, f/2.85 to 5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.72  # no value depends on it

POSITIONS = {  # d2, d11, d17, d22, d26
    1: (1.2, 38.353, 17.025, 7.062, 5.0),
    2: (27.771, 14.834, 15.273, 11.76, 16.739),
    3: (51.41, 1.5, 9.161, 24.506, 27.064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.213e-05, -1.781e-08, 2.95e-11, -2.34e-14),
    13: (0.0, -1.187e-05, 2.76e-09, -6.87e-11, 2.13e-13),
    14: (0.0, 5.237e-06, 6.974e-09, -7.76e-12, 0.0),
    18: (0.0, -1.161e-05, -3.59e-08, 3.16e-11, -3.2e-13),
    19: (0.0, 1.105e-05, 3.13e-09, 1.89e-11, 0.0),
    25: (0.0, -1.16e-05, 2.1e-08, -8.05e-11, 3.29e-13),
}  # fmt: skip


def rows(d2, d11, d17, d22, d26):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (79.571, 5.274, 1.4875),  # 1
        (335.075, d2, None),
        (92.312, 0.3, 1.5273),
        (56.834, 1.8, 1.835),
        (17.052, 9.817, None),  # 5
        (-88.533, 1.2, 1.835),
        (39.682, 2.614, None),
        (60.327, 3.853, 1.9229),
        (-82.616, 1.214, None),
        (-49.685, 1.2, 1.7292),  # 10
        (-169.164, d11, None),
        (INF, 2.0, None),
        (23.533, 4.514, 1.5831),
        (-43.767, 0.279, None),
        (22.946, 4.838, 1.497),  # 15
        (-119.965, 1.0, 1.834),
        (19.175, d17, None),
        (19.524, 7.171, 1.4875),
        (-27.555, 0.3, None),
        (-94.179, 1.2, 1.835),  # 20
        (18.0, 6.086, 1.4875),
        (-48.007, d22, None),
        (-18.094, 1.2, 1.8042),
        (-236.068, 0.5, None),
        (37.222, 3.5, 1.8467),  # 25
        (-315.162, d26, None),
        (INF, 2.0, 1.5168),
        (INF, 2.0, 1.5523),
        (INF, 1.0, None),
        (INF, 0.5, 1.5567),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7649693B2/table-4")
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
