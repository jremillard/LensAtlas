"""Miniature camera lens, 7 elements, 1.152 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-7.77121, 0.00304994, -0.000236768, 8.48496e-05, 3.97499e-05, -2.65948e-06, -2.82817e-06, 3.69432e-07),
    4: (-0.536515, -0.187893, 0.0916876, -0.186667, -0.20171, 0.311568, 0.08673, -0.215871),
    5: (-29.953666, 0.343433, -1.03342, 1.44595, -1.09908, 0.050037, 0.191012, 0.0670344),
    6: (26.998344, 0.0366008, -0.339967, 0.984382, -3.43266, -2.77134e-11, -2.54484e-12, -2.57489e-13),
    8: (-10.386961, 0.118698, -0.333839, 1.0427, -1.1234, 2.20196e-10, 6.14282e-12, 8.35866e-13),
    9: (0.392414, 0.108489, 0.0457168, -0.3925, 0.613981, -1.63502e-07, -2.59908e-08, -4.81175e-09),
    10: (14.720635, -0.0145943, -0.113583, 0.0931483, -0.0397624, -0.0980229, 0.0235361, -0.0155101),
    11: (-0.461798, 0.123476, 0.0247721, -0.0173538, -0.101445, 0.0240951, 0.00550832, -0.00434572),
    12: (-3.37473, 0.231415, -0.387079, 0.272841, -0.20007, -0.0425827, 0.0575821, -0.00368409),
    13: (-7.92389, 0.350389, -0.259872, 0.0766211, -0.00364833, -0.00237555, -0.00101668, 0.000639924),
    14: (-3.244377, -0.154598, -0.0467801, 1.66654e-05, 0.00737235, 0.00223811, 0.000456626, -0.000363053),
    15: (-1.380836, -0.208987, 0.0236098, 0.00855188, -0.00252866, -0.00106503, -0.00013413, 0.000153325),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.60439, 1.0, 1.516798),  # 1
    (7.96451, 0.5, None),
    (18.93663, 0.4, 1.5441),
    (0.76844, 0.540597, None),
    (1.94023, 0.676934, 1.651),  # 5
    (3.20119, 0.207538, None),
    (INF, 0.1, None),
    (3.83917, 0.539072, 1.5441),
    (-1.22057, 0.1, None),
    (4.13728, 0.858031, 1.5441),  # 10
    (-1.01852, 0.05, None),
    (-0.55891, 0.4, 1.651),
    (-1.24635, 0.055216, None),
    (0.8996, 0.378274, 1.5441),
    (1.05988, 0.269153, None),  # 15
    (INF, 0.11, 1.516798),
    (INF, 0.657505, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614600B2/table-2")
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
