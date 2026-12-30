"""Wide-angle lens, 3 elements, 0.48 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-56.4459, -0.159819, -0.0612917, 0.409541, -0.26573),
    2: (-2.06566, 10.1202, -43.787, 354.388, -1337.29),
    3: (-3.44716, 6.40921, -7.62168, 247.696, -1738.69),
    4: (-1.0, 4.53199, 91.7692, -16123.5, 419083.0),
    6: (99.0, -4.01893, -67.838, 1866.86, -12379.8),
    7: (-0.856091, 0.112115, -9.89508, 25.6988, -261.339),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3092, 0.28, 1.544),  # 1
    (0.20293, 0.296, None),
    (0.3896, 0.409, 1.634),
    (1.95055, 0.041, None),
    (INF, 0.087, None),  # 5
    (-4.7539, 0.514, 1.544),
    (-0.35784, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.223, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-4")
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
