"""Telephoto lens, 6 elements, 3.77 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-1.3849, 0.054228, 0.16636, -0.93266, 3.7082, -9.2098, 14.461, -13.975, 7.6006, -1.7909),
    5: (10.873, -0.22531, 0.44875, -0.56807, 0.95977, -2.0861, -0.30943, 7.4408, -9.1537, 3.3987),
    6: (-81.5382, -0.24859, 0.71505, -0.8842, 0.72958, -0.68625, -2.4729, 9.6024, -10.672, 3.9261),
    7: (7.2373, -0.09443, 0.25638, 1.1992, -8.8389, 28.696, -55.371, 64.754, -41.839, 11.468),
    8: (49.154, -0.38943, 1.4037, -9.3239, 40.179, -111.02, 193.74, -206.63, 122.86, -31.087),
    9: (-17.6612, -0.34539, 0.9224, -3.9993, 11.874, -23.298, 29.431, -23.013, 10.143, -1.9153),
    10: (-0.4938, -0.14501, 0.22106, -0.45677, 0.7211, -0.75099, 0.49007, -0.19783, 0.046141, -0.00478),
    11: (-11.4695, -0.21448, 0.32068, -0.47337, 0.58182, -0.45231, 0.21319, -0.05984, 0.009261, -0.00061),
    12: (-45.2005, -0.64016, 0.60614, -0.34471, 0.13258, -0.03455, 0.005975, -0.00066, 4.14e-05, -1.1e-06),
    13: (-7.4547, -0.28271, 0.23768, -0.12844, 0.046572, -0.01146, 0.001873, -0.00019, 1.13e-05, -2.9e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.52),  # 1
    (INF, 0.6841, None),
    (INF, -0.3841, None),
    (1.4154, 0.566, 1.55),
    (4.8993, 0.045, None),  # 5
    (8.8219, 0.2, 1.68),
    (3.7664, 0.4126, None),
    (8.158, 0.2816, 1.55),
    (5.4013, 0.4318, None),
    (17.3265, 0.5084, 1.55),  # 10
    (-2.5716, 0.7395, None),
    (2.3382, 0.32, 1.54),
    (0.915, 0.2973, None),
    (INF, 0.21, 1.52),
    (INF, 0.3877, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733484B2/table-7")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
