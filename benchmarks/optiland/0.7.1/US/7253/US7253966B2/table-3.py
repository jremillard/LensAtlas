"""Zoom lens, 9 elements, 18.60 to 53.00 mm, f/3.4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d10, d19
    1: (40.43, 37.405899),
    2: (5.8, 74.21013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.9175e-05, -3.6407e-08, -7.0866e-10, 5.5257e-12, -1.9195e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (417.869, 3.06, 1.64769),  # 1
        (-417.869, 0.3, None),
        (52.769, 1.2, 1.713),
        (16.014, 6.1, None),
        (40.377, 1.0, 1.78964),  # 5
        (17.579, 3.48, None),
        (33.22, 3.68, 1.80094),
        (129.96, 0.2, None),
        (58.685, 1.9, 1.52538),
        (58.914, d10, None),  # 10
        (INF, 0.6, None),
        (33.947, 2.31, 1.60311),
        (-150.945, 0.28, None),
        (20.221, 4.58, 1.53005),
        (3654.436, 1.53, None),  # 15
        (-54.618, 6.0, 1.6727),
        (16.779, 1.13, None),
        (44.964, 5.3, 1.51742),
        (-25.303, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7253966B2/table-3")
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
