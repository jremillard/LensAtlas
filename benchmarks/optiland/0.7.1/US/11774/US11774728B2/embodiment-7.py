"""US11774728B2/embodiment-7: wide-angle lens, 7 elements, 3.58 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.58 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.6194, 0.515, (1.566, 37.4)),  # 1
    (-5.0335, 0.429, None),
    (INF, -0.284, None),  # 3: stop
    (2.3978, 0.322, (1.562, 44.6)),
    (2.2572, 0.258, None),  # 5
    (4.5386, 0.22, (1.679, 18.4)),
    (4.6276, 0.076, None),
    (INF, -0.042, None),
    (7.7948, 0.727, (1.544, 56)),
    (-3.426, 0.146, None),  # 10
    (-172.0823, 0.25, (1.679, 18.4)),
    (7.9702, 0.604, None),
    (-4.2096, 0.809, (1.544, 56)),
    (-1.1519, 0.265, None),
    (3.1496, 0.569, (1.544, 56)),  # 15
    (0.9846, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.256, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 8.73043323e-02, -2.73368266e-02, 1.02043638e-02, -2.96792841e-03, 6.88628915e-04, -9.73237265e-05, 3.60184366e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-11.3148, 2.71568147e-01, -3.23147398e-01, 4.43927629e-01, -4.27825602e-01, 2.65888649e-01, -9.10671347e-02, 1.29933597e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.58141, 1.62421896e-01, -3.46034934e-01, 5.31296724e-01, -5.17153408e-01, 2.95329569e-01, -7.16973108e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.39206434e-02, 8.47563398e-03, 5.6680241e-02, -4.55555625e-02, 3.00227861e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -4.60781861e-02, -1.03704362e-02, -1.15751284e-01, 4.19695084e-01, -6.53701435e-01, 4.84774725e-01, -1.42556705e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 8.81851886e-03, -1.39397336e-01, 7.65601332e-02, 2.98018535e-02, -4.88640324e-02, 1.3238355e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 7.35261561e-02, -1.16919873e-01, 1.62451237e-02, 9.57417569e-02, -7.50170166e-02, 1.57691197e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -9.90509508e-02, 6.81458685e-02, -5.01960114e-02, -3.52235497e-02, 7.12808394e-02, -3.67951851e-02, 6.23173884e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (90.0, -2.4809504e-01, 6.65455708e-02, 4.93722672e-02, -2.03540157e-01, 1.77886618e-01, -5.47839994e-02, 4.99729803e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-60.3481, -1.34326956e-01, 8.4613698e-03, 1.40003345e-01, -2.8118011e-01, 2.88562451e-01, -1.78453995e-01, 6.76281427e-02, -1.43345208e-02, 1.30213338e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 2.1133744e-02, -6.53019576e-02, 6.72422241e-02, -3.68679189e-02, 1.19948863e-02, -2.40203937e-03, 2.88738004e-04, -1.63867566e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.959006, 1.18498613e-01, -1.63638015e-01, 1.56496618e-01, -9.59191371e-02, 3.36222665e-02, -2.47384391e-03, -2.6738702e-03, 1.09570776e-03, -1.9246151e-04, 1.66853975e-05, -5.82166396e-07, 0.0, 0.0, 0.0),
    15: (0.0, -1.17514685e-01, -7.60309041e-02, 1.60296638e-01, -1.3453008e-01, 7.08453774e-02, -2.58378144e-02, 6.79290059e-03, -1.31216043e-03, 1.87388174e-04, -1.96492625e-05, 1.4764614e-06, -7.54386152e-08, 2.34959095e-09, -3.36527927e-11),
    16: (-1.00754, -3.63547577e-01, 2.47565714e-01, -1.40999727e-01, 6.2289431e-02, -2.0800801e-02, 5.19763013e-03, -9.6822151e-04, 1.33960034e-04, -1.36565573e-05, 1.00936847e-06, -5.24915916e-08, 1.81802353e-09, -3.75891108e-11, 3.50508294e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-7")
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
