"""Zoom lens, 8 elements, 39.298 to 150.5 mm, f/4.99 to 13.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (1.426, 11.402, 7.270149),
    2: (6.731, 6.569, 21.740285),
    3: (12.612, 1.59, 61.256067),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00015428, 1.269e-06, -6.7993e-08, 6.1622e-09),
    13: (0.0, -4.1809e-06, -6.6968e-07, 1.4101e-08, -1.3561e-10),
    15: (0.0, 7.9018e-05, 1.5811e-06, -2.1235e-08, 1.8645e-10),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (13.602, 3.75, 1.497),  # 1
        (-39.868, 0.1, None),
        (-42.611, 1.16, 1.788),
        (75.616, d4, None),
        (-56.461, 1.0, 1.8061),  # 5
        (24.45, 1.5, 1.68893),
        (-1702.697, 1.0, None),
        (INF, 3.0, None),
        (-1372.401, 2.07, 1.48749),
        (-10.712, d10, None),  # 10
        (-15.222, 1.008, 1.803),
        (-96.645, 0.406, None),
        (-86.666, 3.038, 1.76182),
        (-17.654, 1.477, None),
        (-11.325, 1.12, 1.7331),  # 15
        (-69.466, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519095B1/example-7")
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
