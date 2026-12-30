"""Zoom lens, 8 elements, 39.8988 to 151.9911 mm, f/5.1 to 12.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (1.3, 18.5443, 11.2822),
    2: (5.6532, 11.5778, 28.1502),
    3: (13.6738, 5.6813, 52.2898),
    4: (22.9168, 0.8, 78.1944),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (3.8209, -5.242e-05, 6.4023e-07, -7.4883e-09, 3.7296e-10),
    11: (0.0, 2.5788e-05, -6.4022e-07, 1.1646e-08, -1.0021e-10),
    12: (0.0, -1.407e-05, -6.4022e-07, 1.0731e-08, -9.9156e-11),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (43.1015, 2.78, 1.497),  # 1
        (-39.8806, 0.8, 1.72825),
        (-80.4363, d3, None),
        (-16.1258, 0.8, 1.835),
        (6.4644, 3.2, 1.8061),  # 5
        (-90.0913, 1.09, None),
        (INF, 1.88, None),
        (44.8638, 3.4, 1.58313),
        (-7.1402, 0.8, 1.72825),
        (-11.7586, d10, None),  # 10
        (-395.9679, 3.1, 1.68893),
        (-31.9053, 4.24, None),
        (-12.7446, 1.0, 1.755),
        (194.9241, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6271973B1/embodiment-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
