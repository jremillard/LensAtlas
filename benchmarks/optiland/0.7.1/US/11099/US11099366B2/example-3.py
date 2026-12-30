"""Zoom lens, 12 elements, 12.2 to 40.7 mm, f/1.9 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.61  # no value depends on it

POSITIONS = {  # d3, d9, d19, d21, d23, d25
    1: (1.235, 17.677, 2.015, 5.15, 12.296, 1.309435),
    2: (7.127, 6.273, 10.446, 12.586, 3.753, 1.311657),
    3: (19.303, 2.594, 4.847, 28.387, 2.349, 1.311403),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -1.006e-05, -1.1e-07, 2.367e-09, -1.481e-11, 3.218e-14),
    5: (-0.017, -5.867e-05, -1.605e-07, -1.814e-08, 3.047e-10, -2.24e-12),
    11: (-2.173, 5.293e-05, -1.532e-07, 0.0, 0.0, 0.0),
    12: (0.0, -2.009e-06, 9.41e-08, 0.0, 0.0, 0.0),
    18: (0.0, -4.273e-05, 7.466e-08, 0.0, 0.0, 0.0),
    19: (0.0, 2e-05, 3.68e-09, 0.0, 0.0, 0.0),
    22: (0.0, -6.307e-06, 4.267e-08, -3.049e-10, 1.36e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (35.049, 1.074, 2.0027),  # 1
        (25.373, 5.641, 1.8348),
        (110.958, d3, None),
        (188.807, 1.074, 1.7738),
        (10.397, 6.446, None),  # 5
        (-39.303, 0.672, 1.6968),
        (55.37, 0.134, None),
        (29.024, 2.485, 2.0027),
        (1027.71, d9, None),
        (INF, 1.343, None),  # 10
        (13.928, 3.492, 1.7433),
        (-96.886, 0.134, None),
        (15.453, 1.209, 1.8081),
        (10.08, 3.895, None),
        (-13.665, 0.672, 2.001),  # 15
        (53.442, 2.887, 1.497),
        (-19.734, 0.134, None),
        (55.578, 3.828, 1.7725),
        (-14.278, d19, None),
        (-5325.655, 0.806, 1.603),  # 20
        (35.704, d21, None),
        (27.53, 3.358, 1.6935),
        (158.402, d23, None),
        (INF, 3.21, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11099366B2/example-3")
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
