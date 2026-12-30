"""Zoom lens, 6 elements, 28.5 to 118 mm, f/5.6 to 12.8. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d11
    1: (2.95, 11.23, 7.998718),
    2: (1.0, 4.43, 42.017683),
    3: (0.45, 2.78, 70.269132),
    4: (0.3, 2.43, 80.528708),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 7e-05, -2.297e-07, 2.526e-09),
    8: (0.0, 6.217e-05, -3.459e-07, 8.542e-09),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-17.672, 2.83, 1.72916),  # 1
        (-89.839, d2, None),
        (16.827, 5.15, 1.48749),
        (-10.212, 1.5, 1.801),
        (-59.298, 0.2, None),  # 5
        (55.254, 3.1, 1.7275),
        (-16.853, d7, None),
        (-85.56, 2.56, 1.58547),
        (-26.514, 4.7, None),
        (-10.468, 1.4, 1.804),  # 10
        (-158.616, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721107B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
