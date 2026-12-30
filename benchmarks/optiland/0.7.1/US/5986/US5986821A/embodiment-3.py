"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.18 to 11.17. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (10.4871, 8.1549),
    2: (2.1896, 53.088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.17577719, 3.168662529001e-05, -2.276086369473e-07, 7.881860683163e-10, 8.019071244886e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.82961, 1.45, 1.682),  # 1
        (19.19428, 1.1129, None),
        (-16.30584, 2.7502, 1.835),
        (8.74664, 0.0278, None),
        (8.74664, 3.2112, 1.497),  # 5
        (-14.05729, 2.0, None),
        (24.79135, 3.4, 1.555),
        (-13.77877, 0.7, None),
        (INF, d9, None),
        (-48.27016, 2.75, 1.73361),  # 10
        (-14.31991, 1.9421, None),
        (-11.29668, 0.8, 1.835),
        (-24.27405, 1.412, None),
        (-13.75348, 0.8, 1.835),
        (-150.32928, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986821A/embodiment-3")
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
