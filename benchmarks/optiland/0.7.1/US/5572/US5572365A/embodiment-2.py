"""Zoom lens, 10 elements, 39.3 to 130 mm, f/4.3 to 10.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d18
    1: (2.76, 13.87, 10.004532),
    2: (9.85, 6.77, 30.89243),
    3: (14.89, 1.74, 70.419243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.2891e-05, 1.2176e-07, -2.3721e-09, 0.0),
    14: (0.0, 5.7945e-05, 3.1647e-08, 1.9401e-09, 2.8943e-12),
}  # fmt: skip


def rows(d4, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-33.95, 1.4, 1.84666),  # 1
        (-47.044, 0.1, None),
        (35.072, 3.36, 1.48749),
        (-55.208, d4, None),
        (-16.903, 1.4, 1.7725),  # 5
        (19.405, 3.89, 1.80518),
        (46.412, 0.2, None),
        (21.039, 1.4, 1.68893),
        (11.223, 3.27, 1.58913),
        (-65.898, 0.2, None),  # 10
        (47.239, 2.93, 1.58313),
        (-18.615, 1.36, None),
        (INF, d13, None),
        (-66.286, 2.94, 1.58547),
        (-23.483, 2.96, None),  # 15
        (-11.978, 1.5, 1.7725),
        (140.775, 2.0, 1.80518),
        (-1193.816, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572365A/embodiment-2")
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
