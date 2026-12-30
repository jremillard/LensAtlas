"""Miniature camera lens, 3 elements, 2.06 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.3011, -0.17816, 1.5867, -14.491, 36.402, -122.68, 0.0, 0.0),
    3: (3.0, -0.69718, -4.0742, 28.152, -63.941, -186.18, 0.0, 0.0),
    4: (3.0, -0.80776, 3.9154, -17.817, 232.42, -888.22, 0.0, 0.0),
    5: (-1.0, -0.19274, 3.0948, 2.458, 65.766, -148.15, 0.0, 0.0),
    6: (-1.0, -1.1958, -3.6069, 24.086, -106.68, 167.81, -479.96, 661.73),
    7: (-12.294, -0.34054, 0.065389, -0.13654, 0.080445, -0.079537, -0.048011, 0.050241),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.085, None),  # 1
    (0.726, 0.371, 1.542),
    (34.877, 0.091, None),
    (-2.915, 0.223, 1.65),
    (47.17, 0.291, None),  # 5
    (-25.718, 0.72, 1.544),
    (2.32, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.227, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-7")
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
