"""Wide-angle lens, 7 elements, 4.469 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    3: (-1.5573, -0.0063405, -0.0014399, -0.0062927, 0.010956, -0.0082678, 0.0034433, -0.00081542, 0.00010256, -5.3078e-06, 0.0),
    4: (112.34, 0.00015055, -0.016642, 0.023673, -0.019474, 0.0099161, -0.003155, 0.00061053, -6.5736e-05, 3.0198e-06, 0.0),
    13: (-0.007708, 0.00071035, -0.00046963, 0.00012993, -2.1571e-05, 1.8278e-06, -2.2763e-08, -6.9127e-09, 3.4291e-10, 0.0, 0.0),
    14: (11.514, -0.0047822, -0.00023741, 5.9256e-05, -5.7466e-06, -3.3915e-07, 1.7632e-07, -2.2004e-08, 1.367e-09, -4.3299e-11, 5.5824e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-93.673, 1.785, 1.5891),  # 1
    (2.74, 1.753, None),
    (-8.561, 1.019, 1.7015),
    (-52.455, 0.385, None),
    (10.997, 1.504, 1.7725),  # 5
    (-8.089, 0.339, None),
    (26.666, 1.705, 1.5891),
    (-8.998, 0.198, None),
    (6.725, 2.834, 1.5928),
    (-3.602, 0.0, None),  # 10
    (-3.602, 0.756, 1.7847),
    (38.658, 1.371, None),
    (-577.442, 3.632, 1.5891),
    (-35.721, 0.05, None),
    (INF, 0.7, 1.5168),  # 15
    (INF, 1.198, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12800883B2/embodiment-2")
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
