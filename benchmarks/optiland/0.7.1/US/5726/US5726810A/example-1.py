"""Zoom lens, 5 elements, 31 to 57.9 mm, f/6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.804, 6.77, 8.8),
    2: (4.572, 5.007, 13.18),
    3: (5.855, 3.725, 17.41),
    4: (6.858, 2.722, 21.59),
    5: (7.679, 1.9, 25.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -1.0574e-05, 3.8537e-07, -4.0782e-08, 1.7146e-09, -3.544e-11, 2.5218e-13, 2.6456e-15, -5.1845e-17),
    6: (0.0, 7.4391e-05, 5.7942e-06, -3.1094e-07, 1.3769e-08, -2.5608e-10, 1.8017e-12, 0.0, 0.0),
    9: (0.0, 0.000206, -4.5804e-06, 4.9775e-07, -2.6264e-08, 7.9831e-10, -1.3647e-11, 1.2042e-13, -4.1389e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (10.682, 3.2, 1.519),  # 1
        (-71.109, 1.0, 1.668),
        (24.422, 4.95, None),
        (INF, d4, None),
        (-6.5, 1.53, 1.595),  # 5
        (-7.587, 0.19, None),
        (42.991, 3.2, 1.51),
        (-12.677, d8, None),
        (-9.611, 1.5, 1.623),
        (-714.438, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5726810A/example-1")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
