"""Zoom lens, 7 elements, 39 to 115 mm, f/3.8 to 10.9. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d14
    1: (3.5, 12.51, 9.419238),
    2: (2.0, 6.71, 27.874948),
    3: (0.5, 1.63, 76.411562),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.522e-05, 4.468e-07, 1.007e-10),
}  # fmt: skip


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (15.967, 2.27, 1.48882),  # 1
        (22.268, 2.07, None),
        (-13.267, 1.8, 1.834),
        (-28.462, 0.6, None),
        (-53.498, 2.4, 1.4875),  # 5
        (-14.21, d6, None),
        (48.594, 3.16, 1.51823),
        (-9.479, 1.4, 1.804),
        (-16.309, 1.0, None),
        (INF, d10, None),  # 10
        (-28.48, 2.53, 1.58547),
        (-19.464, 4.83, None),
        (-11.623, 1.5, 1.713),
        (-102.342, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6456442B1/embodiment-2")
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
