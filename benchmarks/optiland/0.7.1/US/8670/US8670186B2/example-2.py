"""Zoom lens, 13 elements, 4.74 to 108.97 mm, f/1.67 to 3.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.65, 23.53, 7.45, 11.09),
    2: (22.69, 1.49, 15.56, 2.98),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    13: (0.2661435, -0.0055783791, 0.018502951, -0.08380878, 0.22883906, -0.40828549, 0.50957718, -0.463994, 0.31667363, -0.1648069, 0.066048569, -0.020454941, 0.0048821794, -0.00088938937, 0.00012134201, -1.1997289e-05, 8.1144363e-07, -3.3572686e-08, 6.40642e-10),
    14: (0.1819002, -0.0038851571, 0.00048333654, 2.5146645e-05, -7.7664992e-06, -2.0432233e-06, -3.4832048e-07, -2.5233303e-08, 2.4372757e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (-0.1247221, 0.00014738144, -2.0058097e-05, -8.4030926e-07, -1.466127e-06, -1.8252083e-07, -5.1516039e-08, 4.7515248e-09, -1.5849431e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (-0.0023472, 0.00019404025, 3.846335e-05, -5.7762955e-06, -4.9187995e-06, 2.6211017e-07, -1.0097436e-07, -2.5908759e-08, 3.607792e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (42.7183, 1.3, 1.94595),  # 1
        (29.5628, 5.56, 1.43875),
        (123.0603, 0.1, None),
        (40.969, 4.0, 1.497),
        (285.6443, 0.1, None),  # 5
        (26.694, 3.35, 1.7859),
        (62.389, d7, None),
        (33.4931, 0.6, 1.883),
        (5.4921, 3.5, None),
        (-41.8878, 0.61, 1.90366),  # 10
        (7.3502, 3.05, 1.92286),
        (INF, 0.1, None),
        (35.0, 1.1, 1.53389),
        (43.7705, d14, None),
        (INF, 1.4, None),  # 15
        (10.7291, 3.0, 1.864),
        (23.7647, 0.94, None),
        (8.8377, 0.6, 1.92286),
        (6.7933, d19, None),
        (25.0987, 2.4, 1.497),  # 20
        (-15.717, 0.68, None),
        (-9.0407, 0.55, 1.92286),
        (-13.6351, 0.1, None),
        (134.0522, 2.0, 1.62299),
        (-13.7779, d25, None),  # 25
        (INF, 1.7, 1.5168),
        (INF, 2.32, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8670186B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
