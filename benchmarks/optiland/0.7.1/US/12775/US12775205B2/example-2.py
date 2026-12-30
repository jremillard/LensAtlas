"""Ultra-short projection system with three mirrors, 125x, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.071  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.1061689, 2.073994e-06, -4.391544e-10, 1.949004e-13, -4.812829e-17, 7.116146e-21),
    28: (-4.787871, -2.904389e-08, 1.909389e-12, -8.308591e-17, 2.11295e-21, -2.328039e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.75, 1.51633),  # 1
    (INF, 3.648092, None),
    (-250.28858, 6.0, 1.986125),
    (-49.21333, 0.1, None),
    (33.51972, 8.0, 1.92701),  # 5
    (86.85688, 9.357735, None),
    (434.14453, 2.126957, 1.986125),
    (22.97156, 11.390743, 1.459223),
    (-38.15519, 27.98778, None),
    (39.0007, 7.0, 1.673378),  # 10
    (-113.64727, 15.328936, None),
    (-54.49192, 4.37279, 1.930507),
    (58.30287, 4.0, None),
    (79.10658, 7.0, 1.843691),
    (-52.92728, 4.530482, None),  # 15
    (-27.26682, 7.589622, 1.986125),
    (-39.01552, 64.695899, None),
    (-118.25109, 8.0, 1.9037),
    (-94.77445, 37.635425, None),
    (-442.3688, 19.0, 1.804198),  # 20
    (-188.49008, 30.169182, None),
    (-65.57949, -30.169182, "mirror"),
    (-188.49008, -19.0, 1.804198),
    (-442.3688, -35.635425, None),
    (INF, 35.635425, "mirror"),  # 25
    (-442.3688, 19.0, 1.804198),
    (-188.49008, 51.551139, None),
    (52.78429, -155.0, "mirror"),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12775205B2/example-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fM1"] = None  # this program cannot calculate it
out["fM3"] = None  # this program cannot calculate it
print(json.dumps(out))
