"""Zoom lens, 10 elements, 18.2 to 43.61 mm, f/3.3 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d14, d18, d20
    1: (14.96, 12.67, 2.85, 0.992926),
    2: (4.69, 12.8, 9.98, 0.969862),
    3: (0.76, 12.66, 17.37, 0.97082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.31943e-05, 7.55325e-08, -1.31819e-10, 1.88226e-12),
    5: (0.0, 6.3807e-05, 4.19393e-07, 2.02153e-10, 1.94311e-11),
    11: (0.0, 0.000280499, 1.87534e-06, -6.89355e-08, 1.24876e-09),
}  # fmt: skip


def rows(d4, d14, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-99.788, 1.14, 1.7725),  # 1
        (14.298, 4.29, None),
        (27.428, 2.28, 1.83917),
        (86.749, d4, None),
        (17.305, 2.28, 1.59201),  # 5
        (-317.878, 0.1, None),
        (10.898, 2.66, 1.48749),
        (-225.93, 0.76, 1.84666),
        (33.841, 2.33, None),
        (-14.544, 1.52, 1.7433),  # 10
        (89.21, 0.57, None),
        (INF, 0.57, None),
        (20.674, 3.04, 1.48749),
        (-11.176, d14, None),
        (-9.217, 2.28, 1.94595),  # 15
        (-9.153, 0.0, None),
        (-9.153, 1.14, 1.883),
        (-24.477, d18, None),
        (-107.212, 2.28, 1.6968),
        (-37.044, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547644B2/example-2")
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
