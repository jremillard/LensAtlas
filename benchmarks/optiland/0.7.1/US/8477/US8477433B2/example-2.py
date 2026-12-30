"""Miniature camera lens, 4 elements, 3.22 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.867674, 0.0647311, -0.200332, 1.01103, -2.88516, 4.77706, -5.96143, 0.289704, 0.0, 0.0),
    3: (-5.05133, 0.0203693, -0.425502, 0.921331, -2.46197, 4.09522, -8.53466, 0.724564, 0.0, 0.0),
    4: (90.0, 0.107226, -0.533186, 1.68294, -3.78669, 3.09984, -3.65278, 4.40512, 0.0, 0.0),
    5: (7.62993, 0.192016, -0.647594, 2.68815, -5.70332, 6.33004, -3.781, 2.09276, 0.0, 0.0),
    6: (-90.0, -0.0965199, 0.238002, -0.473006, 0.517934, -0.342032, 0.131438, -0.0271254, 0.0, 0.0),
    7: (-3.09269, -0.293402, 0.747347, -1.1247, 0.959252, -0.457397, 0.114914, -0.0118371, 0.0, 0.0),
    8: (-0.22522, -0.73171, 1.7604, -2.75643, 2.67614, -1.62984, 0.625352, -0.14667, 0.0191964, -0.0010744),
    9: (-16.3366, 0.0199368, -0.150675, 0.16945, -0.11021, 0.0444513, -0.0112963, 0.00175778, -0.000153369, 5.75098e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.089, None),  # 1
    (1.37185, 0.464, 1.544),
    (-13.8045, 0.04, None),
    (-8.7968, 0.275, 1.634),
    (4.1102, 0.762, None),  # 5
    (-55.4222, 0.862, 1.544),
    (-1.19195, 0.305, None),
    (-3.8239, 0.33, 1.53),
    (1.31914, 0.3, None),
    (INF, 0.3, 1.516),  # 10
    (INF, 0.313, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477433B2/example-2")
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
