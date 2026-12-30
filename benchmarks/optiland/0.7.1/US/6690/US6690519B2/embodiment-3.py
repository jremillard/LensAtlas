"""Zoom lens, 17 elements, 29 to 290.01 mm, f/3.5 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d22, d25, d30
    1: (1.73, 28.19, 3.12, 9.95, 38.709681),
    2: (31.75, 14.03, 4.35, 4.81, 73.46051),
    3: (68.46, 2.5, 4.62, 3.31, 90.463499),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.6809e-06, -1.0451e-08, 3.1855e-11, -4.3235e-16),
    27: (0.0, 3.1362e-05, -7.2291e-09, 4.9945e-10, -1.5318e-12),
}  # fmt: skip


def rows(d6, d15, d22, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (82.547, 1.9, 1.80518),  # 1
        (58.563, 0.59, None),
        (59.351, 8.7, 1.497),
        (377.853, 0.2, None),
        (91.611, 5.82, 1.618),  # 5
        (470.826, d6, None),
        (412.572, 0.23, 1.527),
        (174.44, 1.0, 1.83481),
        (18.715, 6.55, None),
        (-53.431, 0.9, 1.804),  # 10
        (71.781, 0.1, None),
        (35.713, 5.51, 1.84666),
        (-41.64, 1.11, None),
        (-27.213, 0.9, 1.816),
        (-1378.747, d15, None),  # 15
        (23.498, 4.9, 1.497),
        (-108.947, 1.08, None),
        (52.83, 2.75, 1.6968),
        (-841.364, 0.1, None),
        (28.546, 4.84, 1.48749),  # 20
        (-34.777, 0.9, 1.80518),
        (71.541, d22, None),
        (-37.646, 3.0, 1.80518),
        (-17.278, 0.9, 1.804),
        (-197.007, d25, None),  # 25
        (46.773, 3.45, 1.58913),
        (-44.018, 0.25, None),
        (-117.02, 3.2, 1.58144),
        (-25.026, 0.9, 1.83481),
        (199.309, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6690519B2/embodiment-3")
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
