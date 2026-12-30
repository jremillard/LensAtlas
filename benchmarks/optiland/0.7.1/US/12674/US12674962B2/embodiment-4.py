"""Miniature camera lens, 4 elements, 1.85 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    2: (-17.677, 0.9943, -6.2899, 30.346, -132.78, 138.23, 1151.6, -4569.2, 727.48, 14700.0, -8734.9),
    3: (16.978, -1.2031, 1.4692, -9.8652, -9.5128, 318.5, -1105.2, 1323.9, -754.94, 364.08, 536.02),
    4: (0.93925, -2.4454, 1.942, 48.98, -152.91, 133.21, 43.76, -117.16, 162.39, 154.41, -618.37),
    5: (-473.79, -1.9149, 4.1214, 6.1988, -17.383, -0.23826, 11.852, 12.013, 11.609, -69.701, -9.7679),
    6: (-38.532, 0.78128, -4.8461, 18.136, -38.729, 13.797, 57.029, -8.0336, -138.88, 38.977, 110.21),
    7: (-1.1165, 1.8266, -3.8261, 5.7032, -4.3867, -5.4906, 10.154, -0.76711, -0.21179, 1.8809, -2.7567),
    8: (-4.238, -0.2066, -1.2578, 4.0927, -6.4212, 5.4653, -2.3804, 0.4161, 0.0036928, 0.00094193, -0.0017695),
    9: (-3.8138, -0.32016, 0.12003, 0.1813, -0.36559, 0.26538, -0.091917, 0.013423, -0.00028542, -0.00012162, 4.4872e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.03, None),  # 1
    (1.227, 0.432, 1.54),
    (-5.295, 0.174, None),
    (-1.25, 0.206, 1.64),
    (-2.947, 0.099, None),  # 5
    (-1.348, 0.322, 1.54),
    (-0.611, 0.123, None),
    (0.943, 0.297, 1.54),
    (0.509, 0.456, None),
    (INF, 0.145, 1.52),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12674962B2/embodiment-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 9, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
out["ih"] = None  # this program cannot calculate it
print(json.dumps(out))
