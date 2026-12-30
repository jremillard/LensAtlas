"""Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (13.924, 8.807041),
    2: (7.13, 30.135204),
    3: (2.999, 65.969812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00020684, -4.3984e-07, 6.7556e-09, 1.3382e-11),
    2: (0.0, -0.00014901, 2.6974e-08, 9.4091e-09, -1.5874e-11),
    7: (0.0, -8.5809e-06, 7.3875e-08, -6.2773e-10, 0.0),
    9: (0.0, 3.5461e-05, 3.4989e-07, 4.6153e-10, 0.0),
    11: (0.1237, 2.7011e-05, 2.3684e-08, 1.5315e-09, 0.0),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (169.47, 2.0, 1.72916),  # 1
        (65.946, 2.5, None),
        (-367.488, 4.0, 1.801),
        (22.822, 3.2, 1.56873),
        (-24.472, 0.2, None),  # 5
        (-165.85, 3.0, 1.56883),
        (-17.64, 1.0, None),
        (INF, d8, None),
        (-85.861, 3.0, 1.58423),
        (-31.341, 5.0, None),  # 10
        (-11.604, 1.8, 1.72916),
        (-137.123, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-6")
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
