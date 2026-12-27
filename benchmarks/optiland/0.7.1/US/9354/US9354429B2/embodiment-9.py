"""US9354429B2/embodiment-9: miniature camera lens, 5 elements, 1.8 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.8 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.73, 0.26, (1.544, 55.9)),  # 1
    (-1.08, 0.03, None),
    (1.09, 0.23, (1.642, 22)),  # 3: stop
    (0.76, 0.09, None),
    (2.84, 0.46, (1.544, 55.9)),  # 5
    (-1.04, 0.36, None),
    (-0.37, 0.23, (1.642, 22)),
    (-0.58, 0.03, None),
    (0.85, 0.42, (1.533, 55.7)),
    (1.14, 0.18, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, 1.0836e-01, 1.4405e-01, -7.5364e-01, 2.188e+00, -4.0707e+00, 2.9671e+00, 0.0),
    2: (-13.727, 1.481e-01, 1.435e-01, -1.1941e+00, 4.1335e+00, -1.1916e+01, 1.351e+01, 4.9383e-01),
    3: (-4.2942, -1.837e-01, -7.5855e-01, -2.1667e-01, -6.8087e+00, 2.4259e-01, 0.0, 0.0),
    4: (-8.3255, 5.6281e-02, -3.0736e-01, -3.9477e+00, -1.4035e+00, 2.4371e+01, -5.4615e-01, 0.0),
    5: (19.272, -2.5246e-01, 2.1415e+00, -5.2349e+00, -8.148e+00, 4.1558e+01, -5.4814e+01, 0.0),
    6: (-9.9339, -9.7004e-01, 2.9384e+00, -7.458e+00, 1.2122e+01, -6.6335e+00, 0.0, 0.0),
    7: (-2.7282, -3.0726e-01, 5.267e-01, -1.3726e-01, -9.7488e-01, 1.7096e+00, -6.7535e+00, 0.0),
    8: (-3.7945, -3.134e-01, 6.8078e-01, 1.2197e-01, -2.2623e-01, -3.7214e-01, 7.2327e-01, 0.0),
    9: (-0.86988, -1.1221e+00, 1.6467e+00, -2.7323e+00, 3.013e+00, -1.8946e+00, 5.0745e-01, 0.0),
    10: (-10.496, 9.5249e-02, -6.3873e-01, 8.6982e-01, -6.8335e-01, 2.8996e-01, -5.3128e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9354429B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
