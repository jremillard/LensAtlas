"""US8611023B2/embodiment-2: miniature camera lens, 5 elements, 3.52 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.52 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.163, None),  # 1: stop
    (1.62566, 0.636, (1.544, 55.9)),
    (23.1214, 0.157, None),
    (33.8856, 0.331, (1.64, 23.3)),
    (2.30205, 0.141, None),  # 5
    (2.11075, 0.285, (1.544, 55.9)),
    (2.2813, 0.141, None),
    (5.6486, 1.372, (1.535, 56.3)),
    (-0.83938, 0.177, None),
    (-3.8331, 0.3, (1.535, 56.3)),  # 10
    (0.89464, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.10592, 2.1514e-01, -1.79989e-01, 1.9304e-01, -1.2989e-01, 3.41999e-02, -2.42747e-02),
    3: (-1.0, -2.2319e-02, -2.82278e-02, -9.22139e-02, 5.23149e-02, -8.40781e-02, 1.78025e-03),
    4: (-20.0, -1.07172e-01, -7.66487e-02, 1.76192e-01, -6.90089e-01, 8.26466e-01, -3.89762e-01),
    5: (-7.93898, -4.31192e-02, -1.67402e-02, 1.63943e-01, -4.50011e-01, 4.35152e-01, -1.45067e-01),
    6: (-0.217779, -1.90672e-01, -4.34381e-02, 2.82914e-01, -4.0288e-01, 1.9978e-01, -2.05908e-02),
    7: (-0.962428, -1.30866e-01, -7.42532e-02, 1.26526e-01, -6.58647e-02, 4.18254e-02, -1.02045e-02),
    8: (-1.0, -1.51088e-02, 3.07202e-02, -2.14144e-01, 3.10583e-01, -1.68513e-01, 3.23821e-02),
    9: (-4.84193, -1.03449e-01, 1.22672e-01, -1.2467e-01, 6.75383e-02, -1.6749e-02, 1.34082e-03),
    10: (2.67056, -8.6064e-02, -4.70149e-02, 3.17395e-02, -1.02564e-02, -1.79212e-03, 1.42931e-03),
    11: (-7.49164, -1.06739e-01, 3.93416e-02, -1.31631e-02, 2.10242e-03, -1.28308e-04, 7.91903e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8611023B2/embodiment-2")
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
