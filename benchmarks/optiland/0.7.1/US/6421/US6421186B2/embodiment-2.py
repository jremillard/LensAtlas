"""Zoom lens, 8 elements, 39 to 140 mm, f/5.3 to 12.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15
    1: (2.58, 13.23, 9.14),
    2: (2.3, 6.34, 34.2),
    3: (2.02, 1.99, 90.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 7.141e-05, 1.977e-07, 3.589e-09),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.518, 2.3, 1.55234),  # 1
        (-296.557, 1.03, None),
        (-17.83, 1.2, 1.8046),
        (19.584, 2.56, 1.7287),
        (-68.966, d5, None),  # 5
        (-219.35, 2.62, 1.48749),
        (-15.969, 0.1, None),
        (111.163, 3.26, 1.49877),
        (-11.101, 1.1, 1.804),
        (-19.45, 1.0, None),  # 10
        (INF, d11, None),
        (-42.253, 2.53, 1.58547),
        (-22.886, 4.17, None),
        (-10.292, 1.4, 1.69),
        (-86.931, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6421186B2/embodiment-2")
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
