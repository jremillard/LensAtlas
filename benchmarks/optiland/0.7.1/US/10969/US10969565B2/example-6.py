"""Dot projector lens, 4 lenses, 4.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1472, 0.77309, -1.2329, 1.5965, 6.2851, -13.052, 0.0, 0.0),
    2: (0.0, 0.94646, 5.7194, -104.54, 1091.2, -5616.3, 12871.0, -10593.0),
    3: (0.0, 0.81481, 16.495, -1210.5, 25863.0, -299700.0, 1683700.0, -3432500.0),
    4: (-12.1134, 3.9765, -26.956, 273.56, -3521.5, 32010.0, -161610.0, 343950.0),
    5: (-60.0, -0.35554, 2.6437, -15.112, 79.214, -234.34, 357.95, -219.81),
    6: (4.365, -0.02367, -3.0676, 34.836, -195.11, 577.65, -839.85, 480.62),
    7: (4.1869, -0.02865, -1.8915, 17.194, -84.513, 217.53, -274.57, 133.78),
    8: (-0.2863, -0.02226, -0.01416, -0.46485, 2.4129, -6.283, 7.6431, -3.5857),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8613, 0.6183, 1.6337),  # 1
    (8.1437, 0.4999, None),
    (-0.5712, 0.28, 1.6337),
    (0.8594, 0.4945, None),
    (-2.6071, 0.3805, 1.526),  # 5
    (-1.7515, 0.05, None),
    (-2.126, 0.5068, 1.86),
    (-1.0716, -0.4615, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-6")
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
