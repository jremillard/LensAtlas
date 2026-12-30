"""Zoom lens, 7 elements, 4.77 to 16.22 mm, f/2.93 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (14.45, 2.64, 4.75, 0.41618),
    2: (5.98, 9.26, 3.5, 0.408428),
    3: (0.96, 18.74, 1.76, 0.440507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.95446, 0.00279257, -0.000130036, 5.53364e-06, -1.39941e-07, 1.45996e-09),
    3: (-19.3004, 0.00131757, -6.73598e-05, 3.02681e-06, -7.7452e-08, 8.09353e-10),
    6: (-0.720684, 0.000230291, 0.000102773, -3.91601e-05, 8.41609e-06, -6.70427e-07),
    11: (0.0, -0.000264377, -4.45967e-05, 4.81903e-08, 9.20816e-08, 0.0),
    14: (0.0, 0.00032497, -6.33529e-05, 7.12831e-06, -3.80055e-07, 7.60719e-09),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (120.0, 1.06, 1.8047),  # 1
        (5.422, 2.158, None),
        (13.035, 1.764, 1.9972),
        (41.661, d4, None),
        (INF, 0.67, None),  # 5
        (4.827, 1.389, 1.8047),
        (26.757, 0.305, None),
        (27.097, 0.916, 1.72916),
        (-15.495, 0.4, 1.7552),
        (4.22, 0.497, None),  # 10
        (15.897, 0.892, 1.52996),
        (-11.144, d12, None),
        (23.104, 1.52, 1.66547),
        (-30.387, d14, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, 0.5, None),
        (INF, 0.37, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817350B2/example-ii")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
