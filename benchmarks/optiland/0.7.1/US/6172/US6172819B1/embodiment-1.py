"""Zoom lens, 8 elements, 29 to 78 mm, f/4.1 to 10.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (7.3, 6.959124),
    2: (3.73, 23.298268),
    3: (1.96, 45.082317),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 7.487e-05, 2.677e-06, -2.21e-08),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.042, 2.08, 1.58267),  # 1
        (61.07, 0.95, None),
        (-11.891, 1.0, 1.834),
        (46.58, 0.72, None),
        (43.3, 3.18, 1.51633),  # 5
        (-11.525, 0.2, None),
        (31.747, 3.58, 1.58267),
        (-7.056, 1.2, 1.834),
        (-12.69, 1.0, None),
        (INF, d10, None),  # 10
        (-23.588, 1.92, 1.58547),
        (-12.107, 2.09, None),
        (-9.471, 1.2, 1.804),
        (-19.023, 1.65, None),
        (-9.68, 1.5, 1.83481),  # 15
        (-28.8, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6172819B1/embodiment-1")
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
