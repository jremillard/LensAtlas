"""Zoom lens, 10 elements, 20.6 to 34 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d19
    1: (16.026, 8.519, 37.0),
    2: (2.243, 1.4, 53.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.74, 5.285e-06, 8.655e-09, 6.283e-12),
    19: (0.0, 6.784e-06, 1.28e-08, -5.151e-11),
}  # fmt: skip


def rows(d6, d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (73.206, 1.5, 1.7725),  # 1
        (16.443, 7.887, None),
        (85.215, 1.5, 1.804),
        (27.101, 6.662, None),
        (32.995, 4.789, 1.84666),  # 5
        (74.7, d6, None),
        (58.537, 4.475, 1.51742),
        (-24.656, 1.5, 1.804),
        (-72.058, d9, None),
        (INF, 1.8, None),  # 10
        (-364.978, 2.647, 1.60729),
        (-32.717, 0.1, None),
        (26.39, 4.928, 1.48749),
        (-26.39, 1.5, 1.834),
        (-560.543, 9.647, None),  # 15
        (41.983, 1.5, 1.84666),
        (21.986, 3.089, None),
        (-89.046, 3.3, 1.58913),
        (-23.799, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246529B1/embodiment-6")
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
