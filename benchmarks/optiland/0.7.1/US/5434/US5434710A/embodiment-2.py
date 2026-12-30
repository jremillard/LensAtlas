"""Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17
    1: (42.55, 7.94, 38.897299),
    2: (16.81, 5.95, 54.746363),
    3: (2.0, 3.94, 80.787506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -3.6206e-05, -3.4581e-08, -1.0641e-10, 1.0068e-12),
}  # fmt: skip


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (58.933, 2.07, 1.72916),  # 1
        (27.525, 8.01, None),
        (130.919, 1.55, 1.734),
        (32.243, 4.51, None),
        (29.514, 4.1, 1.78472),  # 5
        (45.717, d6, None),
        (21.308, 3.89, 1.5725),
        (-1115.393, 0.1, None),
        (35.685, 2.54, 1.63854),
        (76.983, 1.33, None),  # 10
        (-59.182, 1.2, 1.78472),
        (63.5, d12, None),
        (INF, 1.0, None),
        (46.437, 4.14, 1.65844),
        (-28.665, 2.65, None),  # 15
        (-235.059, 2.47, 1.757),
        (30.192, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434710A/embodiment-2")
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
