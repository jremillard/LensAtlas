"""Fisheye lens, 4 elements, 0.779 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.039  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.33357, -0.0983453, 0.00863131, -0.000545666, -0.00298053, 0.00143857, 0.000112224, -4.54416e-05, -1.22838e-05, -2.95927e-06, -1.40839e-06, 8.91248e-07, -4.37492e-08, 3.33282e-08, 2.9808e-09, -4.32151e-09, -6.20097e-10, 2.33163e-10),
    4: (-1.0, 0.73149, -0.508833, 0.37977, 0.285766, -0.189737, -0.240832, -0.0323068, 0.0817282, 0.057003, -0.0140622, 0.0108576, -0.00952693, -0.00498453, -0.00187038, 0.000818598, 0.000886584, 0.000631574, -0.00036773),
    5: (-1.0, 0.334294, -0.319687, 0.317482, 0.0320584, -0.355659, 0.306128, -0.102942, 0.0319689, -0.0282553, 0.00419182, -0.00563791, 0.00495716, 0.00352898, 0.0015684, -0.00237055, 0.00010838, -0.000587375, 0.000358905),
    6: (-1.0, 0.0190033, 0.186217, -0.353576, 0.0770796, 0.51142, -0.410396, -0.0711653, -0.337841, 0.371833, 0.558673, -0.332209, -0.16471, -0.038038, -0.0941914, -0.17651, 0.370926, 0.0582457, -0.123027),
    8: (-1.0, 0.119652, -1.3468, 2.51179, 17.486, -115.878, 256.728, -250.056, 345.578, 43.5775, -5162.46, 12015.5, -4911.7, -733.789, -26004.4, 27493.3, 41015.2, -74440.2, 30512.6),
    9: (-1.0, 0.106413, -0.890215, 2.8523, -4.10034, 1.64776, 0.919673, 1.25999, -1.23668, -4.79543, 5.98199, -1.27982, -0.0477247, -0.704569, -0.0156526, 0.349044, -0.0591671, 0.0039381, -0.013359),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.2808, 1.1, 1.7762),  # 1
    (4.0261, 2.5809, None),
    (-1.3404, 1.1, 1.5334),
    (-41.2413, 0.4439, None),
    (2.9699, 2.0426, 1.61965),  # 5
    (-8.3166, 0.4117, None),
    (INF, 0.2733, None),
    (30.5099, 1.6279, 1.5334),
    (-0.9705, 1.802443, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8611024B2/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
