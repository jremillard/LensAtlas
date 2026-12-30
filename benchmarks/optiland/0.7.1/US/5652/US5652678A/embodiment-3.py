"""Zoom lens, 7 elements, 36.1 to 77.6 mm, f/3.76 to 5.74. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13
    1: (26.284, 46.833314),
    2: (0.992, 77.5841),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.296e-06, 1.423e-08, -1.732e-10, 7.189e-13),
}  # fmt: skip


def rows(d5, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (89.614, 1.6, 1.77279),  # 1
        (19.099, 0.07, 1.49712),
        (18.609, 7.6, None),
        (23.638, 2.5, 1.86074),
        (31.182, d5, None),  # 5
        (26.732, 3.25, 1.58913),
        (-90.747, 1.5, None),
        (19.302, 5.2, 1.5168),
        (157.069, 0.75, None),
        (-53.429, 3.4, 1.7552),  # 10
        (17.93, 2.1, None),
        (-357.871, 2.45, 1.68893),
        (-26.419, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5652678A/embodiment-3")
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
