"""Zoom lens, 12 elements, 29.1 to 68.17 mm, f/3.6 to 4.63. Optiland 0.7.1.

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

POSITIONS = {  # d6, d18, d24
    1: (3.0, 14.506, 6.446822),
    2: (14.198, 7.206, 20.967249),
    3: (26.49, 1.614, 39.340034),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.2286e-05, 9.7844e-08, 2.9158e-10, 4.8489e-12),
}  # fmt: skip


def rows(d6, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-800.0, 2.3, 1.834),  # 1
        (36.57, 2.099, None),
        (39.897, 5.51, 1.51633),
        (-597.969, 0.2, None),
        (49.018, 5.558, 1.6223),  # 5
        (-117.434, d6, None),
        (-52.214, 1.3, 1.72916),
        (16.799, 3.26, None),
        (23.685, 3.647, 1.78472),
        (-43.345, 1.825, None),  # 10
        (INF, 5.801, None),
        (-19.169, 1.308, 1.78472),
        (20.527, 5.278, 1.58913),
        (-24.131, 0.2, None),
        (105.845, 5.156, 1.51633),  # 15
        (-21.946, 0.199, None),
        (-76.006, 3.707, 1.51633),
        (-23.836, d18, None),
        (-44.045, 3.5, 1.80518),
        (-25.625, 0.2, None),  # 20
        (-60.581, 1.88, 1.7725),
        (-2605.015, 6.46, None),
        (-18.782, 2.1, 1.72916),
        (-112.63, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5267084A/example-5")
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
