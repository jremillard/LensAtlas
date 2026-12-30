"""Zoom lens, 7 elements, 29 to 85.7 mm, f/5.7 to 11.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.89944, 7.117035),
    2: (6.48384, 28.782492),
    3: (1.93303, 68.111183),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.00019219, 4.5858e-07, 2.0579e-08),
    10: (0.0, 4.509e-05, -6.2618e-08, 3.1309e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-25.6473, 2.8579, 1.79952),  # 1
        (25.6473, 0.4174, None),
        (29.869, 2.0562, 1.52542),
        (45.3902, 0.8598, None),
        (43.9457, 2.8234, 1.51633),  # 5
        (-23.1161, 0.2672, None),
        (72.8705, 8.0385, 1.48749),
        (-12.1656, 1.0, None),
        (INF, d9, None),
        (-90.2176, 2.7488, 1.52542),  # 10
        (-46.7282, 0.4711, None),
        (-39.7938, 1.8597, 1.48749),
        (-24.7956, 4.1137, None),
        (-11.5049, 1.8, 1.7432),
        (-109.9862, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-8")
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
