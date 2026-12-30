"""Zoom lens, 5 elements, 28.77 to 67.92 mm, f/4.65 to 10.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.53758, 6.95973),
    2: (4.89457, 21.18914),
    3: (1.8, 43.57618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0006, -0.00037009, -1.6781e-05, 1.8767e-09, -4.8619e-11),
    4: (-0.0006, -9.7803e-05, -1.8403e-05, 2.4915e-07, -1.9281e-10),
    8: (-0.0676, 0.0001276, 1.3528e-06, 6.7308e-09, -2.5092e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-107.9718, 1.0, 1.7847),  # 1
        (64.1717, 0.3, None),
        (13.3407, 1.5, 1.69895),
        (12.6075, 2.9915, None),
        (67.2422, 2.8, 1.51633),  # 5
        (-8.8612, 0.8, None),
        (INF, d7, None),
        (-33.1951, 2.147, 1.57501),
        (-24.5356, 4.7422, None),
        (-8.0474, 1.2, 1.72916),  # 10
        (-25.0093, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333824B1/embodiment-1")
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
