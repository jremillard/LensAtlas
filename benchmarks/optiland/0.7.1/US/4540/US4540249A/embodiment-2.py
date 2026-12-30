"""Zoom lens, 10 elements, 21.5 to 34.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (37.28, 36.76),
    2: (15.27, 50.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.7e-05, -4.521e-10, -3.719e-14, 3.4e-13),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (64.919, 2.4, 1.78797),  # 1
        (20.92, 6.0, None),
        (33.477, 2.0, 1.49108),
        (20.822, 6.0, None),
        (54.472, 3.0, 1.72825),  # 5
        (88.146, d6, None),
        (66.935, 1.8, 1.6727),
        (-90.139, 1.0, None),
        (INF, 2.0, None),
        (29.859, 4.5, 1.62588),  # 10
        (-17.539, 1.0, 1.79668),
        (34.344, 0.1, None),
        (22.33, 9.5, 1.54739),
        (-25.976, 2.0, None),
        (-33.725, 1.5, 1.80518),  # 15
        (23.194, 2.0, None),
        (-53.782, 3.5, 1.50137),
        (-18.255, 0.4, None),
        (35.814, 3.5, 1.5186),
        (-700.199, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-2")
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
