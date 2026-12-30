"""Zoom lens, 19 elements, 7.8 to 52.35 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d16, d22, d27, d34
    1: (0.79674, 9.73443, 0.58097, 7.78114, 25.20443),
    2: (19.59573, 0.82963, 18.54715, 1.18423, 33.99531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.859e-05, 4.6947e-07, -7.2232e-09, 2.7844e-11),
    29: (0.0, 3.3924e-05, 7.1976e-10, -3.199e-10, 2.0128e-12),
}  # fmt: skip


def rows(d8, d16, d22, d27, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 2.77, None),  # 1
        (INF, 2.5, 1.5168),
        (INF, 0.8, None),
        (68.2442, 1.5, 1.860741),
        (33.7783, 11.8, 1.593189),  # 5
        (-343.7562, 0.05, None),
        (27.005, 7.0, 1.748099),
        (67.2635, d8, None),
        (112.5317, 1.2, 1.840421),
        (9.5639, 4.3, None),  # 10
        (-20.7077, 0.8, 1.840421),
        (9.976, 3.5, 1.69911),
        (-10.6698, 0.3, None),
        (-9.7544, 0.8, 1.840421),
        (17.0776, 2.5, 1.74),  # 15
        (-283.817, d16, None),
        (INF, 1.5, None),
        (65.0682, 4.5, 1.48749),
        (-7.1783, 1.0, 1.772789),
        (-15.2368, 0.054, None),  # 20
        (-103.0597, 2.7, 1.48749),
        (-12.2145, d22, None),
        (-19.0418, 1.0, 1.748099),
        (73.3497, 0.2, None),
        (28.2941, 5.0, 1.6727),  # 25
        (-12.8238, 0.8, 1.713),
        (-337.8415, d27, None),
        (26.5356, 3.5, 1.51835),
        (-46.5262, 0.1, None),
        (396.0539, 1.0, 1.860741),  # 30
        (18.1581, 3.7, 1.49782),
        (-56.1679, 0.1, None),
        (41.0877, 3.7, 1.49782),
        (-45.1588, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5933281A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[3:8], first=4))
out["fg2"] = focal_length(build(table[8:16], first=9))
out["fg3"] = focal_length(build(table[16:22], first=17))
out["fg4"] = focal_length(build(table[22:27], first=23))
out["fg5"] = focal_length(build(table[27:34], first=28))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
