"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.316, 8.979853),
    2: (8.035, 33.255815),
    3: (3.001, 74.029291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.0579e-05, -1.1944e-07, 7.0422e-10, -1.9634e-11),
    2: (0.0, 0.00011863, 4.2109e-07, 3.8284e-09, -5.6697e-14),
    7: (0.0, 2.4523e-05, -6.8471e-09, 1.8336e-09, 0.0),
    8: (0.0, -1.0844e-05, -1.693e-07, 7.8241e-10, 0.0),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (1000.0, 2.0, 1.72916),  # 1
        (38.281, 3.9, None),
        (47.381, 6.5, 1.78472),
        (22.856, 6.3, 1.58913),
        (-14.632, 1.0, None),  # 5
        (INF, d6, None),
        (-52.126, 3.0, 1.58423),
        (-24.493, 4.7, None),
        (-12.057, 1.8, 1.72916),
        (-83.059, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-7")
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
