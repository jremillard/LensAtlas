"""Zoom lens, 7 elements, 6.35 to 23.92 mm, f/2.82 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (22.255, 4.96, 2.79),
    2: (6.046, 12.784, 2.57),
    3: (0.7, 21.661, 2.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.60624e-06, 1.33371e-06, -2.0256e-07, 5.38341e-09),
    4: (0.0, -0.000161223, 6.12516e-07, -1.90465e-07, 4.8729e-09),
    11: (0.0, -0.00592328, -0.000240059, 3.70864e-05, -1.27085e-06),
    12: (0.0, -0.00323829, -0.000117206, 5.55108e-05, -2.21768e-06),
    13: (0.0, 0.000550747, -0.000156514, 1.2388e-05, -3.00326e-07),
    14: (0.0, 0.00115374, -0.000184247, 1.36615e-05, -3.19208e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.6, 1.64),  # 1
        (8.0826, 2.718, None),
        (16.5909, 1.7, 1.583),
        (49.6574, d4, None),
        (INF, 0.1, None),  # 5
        (11.697, 1.0, 1.92286),
        (11.9641, 0.1, None),
        (5.901, 2.747, 1.835),
        (-6.9283, 1.3, 1.72825),
        (6.1689, 0.7, None),  # 10
        (20.4847, 0.88, 1.5247),
        (16.0271, d12, None),
        (105.7847, 1.65, 1.5247),
        (-10.6161, d14, None),
        (INF, 0.4, 1.45847),  # 15
        (INF, 1.0, None),
        (INF, 0.5, 1.56883),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7742236B2/embodiment-4")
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
