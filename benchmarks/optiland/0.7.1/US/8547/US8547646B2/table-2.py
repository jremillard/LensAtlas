"""Zoom lens, 6 elements, 5.04 to 23.95 mm, f/3.64 to 6.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.2761, 4.6801, 2.2637),
    2: (6.165, 9.8188, 2.1361),
    3: (0.61, 20.3133, 2.4348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.000190605, -4.74056e-06, 2.43496e-07, -3.13685e-09),
    4: (-1.0, -0.000402146, -3.82411e-06, 2.77395e-07, -5.62687e-09),
    5: (-3.62708, 0.00179689, -7.87258e-05, 2.63601e-06, -1.6808e-07),
    6: (-1.0, 0.000286809, -4.88853e-06, 3.46043e-07, -1.37397e-07),
    11: (-1.0, -0.00047294, -6.05292e-06, 2.8562e-06, -8.36964e-09),
    12: (-1.0, -0.000436722, -3.96137e-06, 1.69117e-06, 4.64891e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (413.40668, 0.5, 1.890397),  # 1
        (7.33036, 1.510654, None),
        (10.35433, 1.60611, 2.0988),
        (16.26243, d4, None),
        (5.51674, 1.428697, 1.58913),  # 5
        (-30.79599, 0.1, None),
        (7.50894, 1.538652, 1.836069),
        (-8.61441, 0.4, 1.671977),
        (3.26451, 0.7, None),
        (INF, d10, None),  # 10
        (-46.5271, 1.415888, 1.5312),
        (-9.82793, d12, None),
        (INF, 0.3, 1.516798),
        (INF, 0.3, None),
        (INF, 0.5, 1.516798),  # 15
        (INF, 0.5, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547646B2/table-2")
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
