"""Wide-angle lens, 6 elements, 5.75 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.365, 0.008, 0.017, -0.054, 0.141, -0.223, 0.197, -0.09, 0.016, 0.0),
    2: (0.0, 0.055, -0.037, -0.047, 0.123, -0.151, 0.09, -0.023, 0.002, 0.0),
    3: (0.0, 0.015, -0.047, 0.502, -2.58, 7.96, -14.586, 15.821, -9.32, 2.307),
    4: (-8.148, -0.007, 0.163, -1.304, 4.341, -8.515, 9.083, -2.452, -3.068, 1.922),
    6: (84.363, 0.007, -0.085, -0.588, 1.002, -1.184, 1.712, -1.247, 0.0, 0.0),
    7: (-34.536, 0.225, 0.857, -11.874, 91.722, -436.916, 1301.853, -2356.42, 2362.081, -1003.98),
    8: (84.778, 0.112, 0.274, -0.966, 6.41, -19.477, 31.752, -28.594, 11.168, 0.0),
    9: (98.9, -0.141, 0.282, -0.566, 3.297, -9.778, 16.22, -14.129, 4.842, 0.0),
    10: (99.0, -0.229, -0.081, 0.695, -2.066, 3.613, -3.636, 2.059, -0.604, 0.071),
    11: (-63.019, -0.088, -0.035, 0.097, -0.139, 0.137, -0.082, 0.028, -0.005, 0.0),
    12: (-99.0, -0.102, 0.105, -0.069, 0.019, 0.0, 0.001, -0.001, 0.0, 0.0),
    13: (0.0, -0.128, 0.124, -0.12, 0.095, -0.054, 0.02, -0.005, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4433, 0.9847, 1.544),  # 1
    (728.5499, 0.2, None),
    (13.059, 0.2336, 1.661),
    (2.1141, 0.1285, None),
    (INF, 0.1001, None),  # 5
    (-36.0676, 0.2356, 1.65),
    (-5.415, 0.1, None),
    (-12.1269, 0.23, 1.544),
    (8.8765, 0.605, None),
    (-47.3505, 0.3875, 1.544),  # 10
    (4.023, 0.5563, None),
    (-10.5945, 0.6078, 1.65),
    (-7.2239, 0.1001, None),
    (INF, 0.21, 1.519),
    (INF, 0.5804, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11474326B2/example-1")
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
