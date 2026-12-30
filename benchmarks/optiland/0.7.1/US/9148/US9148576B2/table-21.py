"""Zoom lens, 22 elements, 9.27 to 130.94 mm, f/3.5533 to 5.8014. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d15, d28, d32, d34
    1: (0.415, 24.4257, 1.408, 5.1559, 0.516),
    2: (27.3053, 6.4675, 2.8534, 3.7105, 15.9041),
    3: (40.9217, 1.5, 1.5255, 5.0383, 19.415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.35886e-05, -5.169e-07, 4.32183e-09, -1.69535e-11),
    17: (0.0, -0.000100611, 9.45393e-07, -3.09257e-08, -3.45772e-10),
    18: (0.0, 0.000230712, -1.29334e-08, -3.64331e-08, 0.0),
    21: (0.0, -1.81099e-05, -2.09951e-07, -8.74078e-09, 3.55913e-10),
    35: (0.0, -5.54443e-06, 1.2492e-07, -1.94726e-10, 0.0),
}  # fmt: skip


def rows(d6, d15, d28, d32, d34):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (67.0027, 1.3, 1.91048),  # 1
        (40.234, 0.01, 1.57046),
        (40.234, 6.08, 1.49845),
        (-794.8341, 0.2, None),
        (38.8102, 4.2157, 1.59489),  # 5
        (164.1604, d6, None),
        (81.1825, 0.2, 1.517),
        (67.7585, 0.8, 1.91695),
        (9.1243, 4.551, None),
        (-25.0778, 0.63, 1.88622),  # 10
        (27.2576, 0.4, None),
        (20.6797, 2.8798, 1.93323),
        (-35.8254, 0.7873, None),
        (-18.2251, 0.6, 1.77621),
        (-29.996, d15, None),  # 15
        (INF, 1.2, None),
        (10.0444, 2.7, 1.59625),
        (-26.233, 0.2, None),
        (87.779, 0.5, 1.88288),
        (11.532, 1.68, None),  # 20
        (40.2913, 2.28, 1.58547),
        (-13.242, 0.01, 1.57046),
        (-13.242, 0.5, 1.91048),
        (-22.1094, 0.88, None),
        (31.6556, 0.5, 1.91695),  # 25
        (12.2444, 0.01, 1.57046),
        (12.2444, 3.1524, 1.62032),
        (-13.1686, d28, None),
        (34.3534, 1.343, 1.81263),
        (-73.7708, 0.01, 1.57046),  # 30
        (-73.7708, 0.5, 1.80831),
        (9.5086, d32, None),
        (-14.5628, 0.63, 1.81263),
        (-22.8634, d34, None),
        (-52.1333, 1.9752, 1.73234),  # 35
        (-22.2809, 9.865, None),
        (INF, 2.8, 1.51872),
        (INF, 1.0, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9148576B2/table-21")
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
