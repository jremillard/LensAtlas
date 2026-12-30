"""Zoom lens, 14 elements, 15.5 to 46 mm, f/2.54 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.78  # no value depends on it

POSITIONS = {  # d6, d9, d11, d17, d19, d22, d25
    1: (36.83, 1.44, 2.4, 8.65, 7.16, 0.77, 42.567696),
    2: (11.75, 10.29, 18.62, 6.79, 3.71, 6.08, 42.578375),
    3: (2.35, 1.46, 36.85, 2.17, 1.78, 12.63, 42.578405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.99107, 6.19159e-06, -3.22667e-09, 5.52229e-12, -4.81977e-15, 2.37317e-18),
    10: (0.0, -3.88179e-06, 6.19439e-09, -4.66883e-11, 1.38796e-13, -1.53199e-16),
    18: (0.0, 2.8048e-06, -3.1792e-08, 6.38976e-10, -5.01093e-12, 1.4163e-14),
}  # fmt: skip


def rows(d6, d9, d11, d17, d19, d22, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (139.603, 2.7, 1.496999),  # 1
        (22.128, 23.73, None),
        (-69.393, 1.5, 1.729157),
        (84.529, 3.44, None),
        (80.615, 5.91, 1.651597),  # 5
        (-3630.207, d6, None),
        (163.62, 7.5, 1.6393),
        (-31.897, 1.35, 1.805181),
        (-68.026, d9, None),
        (48.822, 8.18, 1.43875),  # 10
        (-52.537, d11, None),
        (INF, 2.25, None),
        (-89.826, 0.8, 1.834807),
        (19.759, 3.51, 1.84666),
        (270.773, 3.92, None),  # 15
        (-24.598, 1.2, 1.517417),
        (112.189, d17, None),
        (200.164, 5.93, 1.43875),
        (-27.985, d19, None),
        (-669.709, 5.82, 1.59522),  # 20
        (-25.307, 0.9, 2.0033),
        (-39.511, d22, None),
        (65.278, 6.98, 1.59522),
        (-31.268, 0.9, 1.95375),
        (-80.489, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9904044B2/embodiment-7")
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
