"""Zoom lens, 13 elements, 4.85 to 103 mm, f/1.66 to 3.4. Optiland 0.7.1.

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
    1: (0.65, 24.85, 9.08, 9.16),
    2: (24.01, 1.49, 15.22, 3.03),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    13: (0.2611764, -0.0056112744, 0.018472342, -0.083800974, 0.2288406, -0.40828545, 0.50957715, -0.463994, 0.31667363, -0.1648069, 0.066048569, -0.020454941, 0.0048821794, -0.00088938937, 0.00012134201, -1.1997289e-05, 8.1144363e-07, -3.3572686e-08, 6.40642e-10),
    14: (0.1797938, -0.0039770122, 0.00046568032, 2.7269815e-05, -7.3285772e-06, -2.0248949e-06, -3.5960454e-07, -2.716684e-08, 2.4562338e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (-0.0914422, 0.00025007142, -4.5247178e-05, -5.6881078e-07, -4.3542743e-07, 1.4000261e-08, -3.0040236e-08, -4.5388953e-09, 6.5099726e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.0099415, 0.00036143324, 8.9948661e-05, -5.6759826e-06, -2.7739453e-06, 3.9461639e-07, -2.7307191e-08, -1.1541869e-08, 1.6942914e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (52.9556, 1.3, 1.84666),  # 1
        (30.8076, 5.51, 1.497),
        (152.2689, 0.1, None),
        (37.1946, 3.8, 1.497),
        (226.7644, 0.1, None),  # 5
        (28.3054, 3.5, 1.72916),
        (65.6452, d7, None),
        (49.6015, 0.6, 1.883),
        (5.7278, 2.8, None),
        (-70.0909, 0.61, 1.90366),  # 10
        (7.9254, 3.05, 1.92286),
        (INF, 0.1, None),
        (32.5958, 1.1, 1.53389),
        (31.3837, d14, None),
        (INF, 1.4, None),  # 15
        (8.5215, 3.0, 1.80348),
        (33.5477, 0.72, None),
        (10.5, 0.6, 1.92286),
        (6.4, d19, None),
        (18.9108, 2.4, 1.48749),  # 20
        (-18.9108, 0.68, None),
        (-9.5251, 0.55, 1.92286),
        (-13.6206, 0.39, None),
        (INF, 1.8, 1.62299),
        (-14.3151, d25, None),  # 25
        (INF, 1.7, 1.5168),
        (INF, 2.25, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8670186B2/example-6")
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
