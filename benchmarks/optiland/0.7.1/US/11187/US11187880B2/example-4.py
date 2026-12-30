"""Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 23.853, 22.612, 3.282, 4.211),
    2: (17.533, 10.14, 10.389, 10.771, 5.156),
    3: (32.715, 1.486, 3.023, 19.647, 10.467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 5.0573e-06, -4.0151e-08, 1.1889e-10, -2.0064e-13, 1.0081e-16),
    6: (0.0, -4.3685e-06, -6.343e-08, 1.6916e-10, -3.7142e-13, 2.3792e-16),
    13: (0.0, -5.5264e-06, -8.9029e-09, 2.5309e-11, -6.7619e-15, 0.0),
    14: (0.0, 2.6556e-06, -5.1768e-09, 2.7037e-11, 0.0, 0.0),
    29: (0.0, -8.154e-06, -3.3874e-08, 1.7956e-10, -5.026e-13, 0.0),
    30: (0.0, 2.8799e-06, -3.3871e-08, 2.0673e-10, -5.0303e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (102.8, 6.912, 1.7433),  # 1
        (206.015, d2, None),
        (102.837, 3.02, 1.91082),
        (24.039, 9.368, None),
        (53.438, 2.626, 1.58313),  # 5
        (25.99, 11.076, None),
        (-45.752, 1.983, 1.497),
        (59.851, 6.314, 2.001),
        (-1250.354, d9, None),
        (76.209, 1.851, 1.48749),  # 10
        (48.642, 3.952, 1.84666),
        (91.135, d12, None),
        (157.123, 3.572, 1.58313),
        (-176.09, 3.967, None),
        (INF, 3.393, None),  # 15
        (-228.783, 2.101, 1.762),
        (38.136, 13.571, 1.59282),
        (-62.276, 0.263, None),
        (82.297, 13.672, 1.497),
        (-42.036, 0.263, None),  # 20
        (61.998, 2.101, 1.8061),
        (22.748, 12.065, 1.59282),
        (235.084, d23, None),
        (181.236, 1.26, 1.762),
        (17.349, 3.832, 1.84666),  # 25
        (26.272, d26, None),
        (28.201, 10.783, 1.497),
        (-34.501, 0.692, None),
        (-94.394, 1.838, 1.8086),
        (-3865.509, 19.851, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187880B2/example-4")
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
