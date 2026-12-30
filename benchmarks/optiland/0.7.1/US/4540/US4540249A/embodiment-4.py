"""Zoom lens, 12 elements, 21.5 to 40.43 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d23
    1: (27.79, 41.11),
    2: (0.45, 60.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.365e-05, 1.277e-09, 4.86e-11, 7e-14),
}  # fmt: skip


def rows(d8, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (64.0, 2.4, 1.78797),  # 1
        (25.0, 4.35, None),
        (32.377, 2.0, 1.49823),
        (20.597, 4.0, None),
        (52.0, 2.0, 1.78797),  # 5
        (23.391, 8.0, None),
        (30.761, 3.0, 1.72825),
        (73.742, d8, None),
        (66.015, 1.8, 1.66446),
        (-83.552, 1.0, None),  # 10
        (INF, 2.0, None),
        (28.422, 3.0, 1.6223),
        (-19.165, 1.0, 1.79668),
        (33.767, 0.1, None),
        (21.715, 1.0, 1.54739),  # 15
        (16.01, 4.0, 1.54814),
        (-52.192, 3.1, None),
        (-41.838, 1.5, 1.80518),
        (25.09, 2.0, None),
        (-49.505, 3.5, 1.50137),  # 20
        (-18.307, 0.4, None),
        (323.983, 2.8, 1.51835),
        (-32.421, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-4")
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
print(json.dumps(out))
