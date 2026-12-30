"""Zoom lens, 8 elements, 39 to 135 mm, f/5.3 to 12.5. Optiland 0.7.1.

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
    1: (4.06, 11.6, 10.742825),
    2: (3.6, 5.62, 35.439607),
    3: (3.14, 1.99, 86.877288),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.848e-05, -4.397e-08, 0.0),
    12: (0.0, 7.054e-05, 3.686e-07, 2.59e-09),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.813, 2.3, 1.48),  # 1
        (-593.823, 0.93, None),
        (-18.11, 1.2, 1.64757),
        (75.529, 2.06, 1.68893),
        (-385.488, d5, None),  # 5
        (-1535.221, 2.62, 1.48749),
        (-24.075, 0.1, None),
        (38.413, 3.26, 1.52882),
        (-10.631, 1.1, 1.81612),
        (-19.305, 1.0, None),  # 10
        (INF, d11, None),
        (-56.547, 2.53, 1.58547),
        (-21.271, 3.45, None),
        (-10.106, 1.4, 1.775),
        (-102.555, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6421186B2/embodiment-1")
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
