"""Miniature camera lens, 6 elements, 2.83 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.6027, -0.027278, 0.14119, -0.33789, -2.0299, 8.399, -10.058),
    3: (0.0, -0.54362, 0.88317, -1.7012, 0.14407, 0.66949, -0.34243),
    4: (-7.2286, -0.25632, 0.65866, -1.8268, -0.52917, 5.8302, -7.9848),
    5: (-4.3823, -0.15591, 0.25435, -0.65986, 0.45416, -0.26226, 0.0048091),
    6: (-2.1551, -0.15091, -0.017033, -0.011738, -0.10724, 0.16542, -0.033066),
    7: (2.1714, -0.0088559, -0.17726, 0.007525, -0.011816, 0.076299, -0.017865),
    8: (-1.6969, 0.46932, -0.80602, 1.0985, -0.99476, 0.57139, -0.171),
    9: (-2.1549, 0.18534, -0.21652, 0.33559, -0.26455, 0.099179, -0.01458),
    10: (-13.94, -0.15745, 0.19911, -0.10662, 0.014964, 0.0062629, -0.0023608),
    11: (-5.5587, -0.034212, 0.0019661, 0.10841, -0.086165, 0.025445, -0.0026921),
    12: (-15.497, -0.12472, 0.037232, -0.0063759, 0.0005673, 0.00016531, -3.5621e-05),
    13: (-4.3247, -0.086055, 0.028202, -0.0071746, 0.0011297, -0.00011439, 5.5953e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.035, None),  # 1
    (2.786, 0.298, 1.544),
    (2.367, 0.056, None),
    (1.356, 0.313, 1.544),
    (1.868, 0.138, None),  # 5
    (2.811, 0.566, 1.544),
    (-4.141, 0.224, None),
    (-0.722, 0.279, 1.634),
    (-1.574, 0.04, None),
    (3.521, 0.681, 1.544),  # 10
    (-1.017, 0.035, None),
    (2.093, 0.453, 1.535),
    (0.697, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.351, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8743477B2/embodiment-1")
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
