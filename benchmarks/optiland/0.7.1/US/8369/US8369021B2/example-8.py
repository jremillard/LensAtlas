"""Zoom lens, 10 elements, 9.8 to 27.6 mm, f/3.63 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (20.25218, 6.13977, 4.000239),
    2: (8.32372, 12.62652, 4.000425),
    3: (1.13626, 23.63435, 4.000888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-155.3886, 4.4581e-05, 5.19e-06, 1.2297e-08, -2.6833e-09),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (115.9747, 2.0, 1.64),  # 1
        (-68.982, 0.1, None),
        (100.0798, 1.0, 1.835),
        (8.8788, 3.2, None),
        (-99.6193, 1.0, 1.5168),  # 5
        (26.1734, 0.6, None),
        (14.2994, 2.0, 1.84666),
        (36.0022, d8, None),
        (INF, 0.5, None),
        (13.4448, 1.594, 1.6968),  # 10
        (59.947, 1.0, None),
        (12.9107, 2.0, 1.603),
        (-106.208, 1.0, 1.90366),
        (21.0886, 3.7407, None),
        (21.1966, 3.0, 1.49782),  # 15
        (-14.8929, 1.0, 1.8061),
        (-51.6483, d17, None),
        (3781.778, 2.6, 1.48749),
        (-55.1517, 2.1874, None),
        (INF, 3.26, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369021B2/example-8")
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
