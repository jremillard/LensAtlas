"""Zoom lens, 7 elements, 8.14 to 23.36 mm, f/1.86 to 3.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (20.73, 3.37, 1.25, 3.21),
    2: (8.82, 4.61, 6.45, 1.29),
    3: (6.35, 17.03, 4.81, 0.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.515, 3.92602e-05, -1.48623e-08, 0.0, 1.85395e-12),
    2: (-2.154, 5.13992e-05, -9.41584e-08, 5.04242e-09, 0.0),
    3: (-0.175, -7.40812e-06, -3.5608e-07, -2.19131e-08, -7.65694e-11),
    4: (-17.795, -1.27019e-05, -4.94424e-07, -7.21058e-09, -1.04401e-11),
    5: (0.19, -0.000108305, -2.85168e-06, -4.27801e-08, -1.9259e-09),
    11: (-11.837, -0.000175086, -2.27012e-06, -3.09026e-07, 0.0),
    12: (-0.838, -6.93379e-05, -6.51775e-06, -5.91578e-08, -3.0257e-09),
    13: (-2.977, -0.00109868, 5.00073e-05, 0.0, 0.0),
    14: (0.0, 0.0, 4.46816e-05, 1.02875e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-22.732, 0.9, 1.43875),  # 1
        (14.93, d2, None),
        (13.675, 2.22, 1.7432),
        (-35.635, 0.1, None),
        (6.567, 2.89, 1.8061),  # 5
        (36.857, 0.5, 2.00069),
        (4.934, 1.72, None),
        (INF, d8, None),
        (-8.94, 0.8, 1.92286),
        (-16.369, 0.18, None),  # 10
        (45.839, 2.55, 1.8061),
        (-11.2, d12, None),
        (-10.49, 1.0, 1.52542),
        (-7.694, d14, None),
        (INF, 0.74, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.49, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382547B2/example-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
