"""Zoom lens, 12 elements, 77.25 to 289.96 mm, f/4.6 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (2.0, 30.45, 57.761527),
    2: (41.3, 11.41, 72.260109),
    3: (47.65, 2.5, 86.542719),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 6.5887e-06, 1.1114e-09, 7.8836e-12),
}  # fmt: skip


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (76.414, 5.93, 1.48749),  # 1
        (1192.266, 0.1, None),
        (87.97, 1.6, 1.80518),
        (55.4, 1.22, None),
        (68.652, 6.09, 1.51633),  # 5
        (3673.768, d6, None),
        (-615.957, 1.2, 1.734),
        (19.297, 4.73, 1.80518),
        (55.66, 2.82, None),
        (-52.89, 1.0, 1.8061),  # 10
        (212.377, d11, None),
        (37.843, 4.8, 1.51633),
        (-104.394, 0.1, None),
        (25.137, 5.46, 1.48749),
        (-283.029, 1.1, 1.80518),  # 15
        (43.698, 0.2, 1.527),
        (49.826, 23.5, None),
        (44.43, 3.36, 1.64769),
        (-50.253, 4.95, None),
        (-24.878, 1.1, 1.804),  # 20
        (222.285, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6778331B2/embodiment-2")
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
