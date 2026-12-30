"""Miniature camera lens, 5 elements, 4.254 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.5265501, 0.29190562, -0.18762778, 0.14614789, 0.0062258698, -0.047411334, -0.015296803),
    2: (10.000009, 0.013143486, 0.055103579, -0.15456611, 0.29475952, -0.33351121, 0.14510419),
    4: (-10.000009, 0.065247669, 0.035636174, 0.15095808, -0.58396935, 0.8163883, -0.35207862),
    5: (10.000009, 0.047123716, 0.042991079, 0.048513067, -0.10667783, 0.46743601, -0.24504978),
    6: (4.1238214, -0.12819542, -0.077877029, 0.25896284, -0.24813419, 0.064372891, 0.0),
    7: (-2.2808129, -0.1015961, -0.060452884, 0.11771751, -0.046497424, 0.02436782, 0.0),
    8: (0.0874605, 0.10782875, 0.064061724, -0.18937429, 0.19663116, -0.098025674, 0.014531885),
    9: (-2.5607581, 0.029513392, 0.10249242, -0.10926751, 0.044858286, -0.009987611, 0.00054216417),
    10: (-30.000009, -0.083910947, 0.039014527, -0.011950953, 0.0024345997, -0.00027593752, 1.2370228e-05),
    11: (-10.0000089, -0.090120872, 0.037461949, -0.012606655, 0.0024300184, -0.000241685, 9.3477167e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.25123, 0.49, 1.5434),  # 1
    (-85.9148, 0.091, None),
    (INF, 0.0, None),
    (-23.50704, 0.273, 1.63551),
    (2.92397, 0.349, None),  # 5
    (-2.76774, 0.406, 1.63551),
    (-2.99031, 0.561, None),
    (-1.42223, 0.2, 1.5434),
    (-1.01454, 0.594, None),
    (14.88108, 0.2, 1.5434),  # 10
    (1.67926, 0.5, None),
    (INF, 0.3, 1.5168),
    (INF, 0.462, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9256053B2/example-1")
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
