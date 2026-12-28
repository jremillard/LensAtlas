"""US10268023B1/embodiment-1: miniature camera lens, 7 elements, 3.899 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.899 / 2.15
HALF_FIELD = 37.375

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.16, 0.24, (1.8211, 24.06)),
    (1.424, 0.069, None),
    (2.064, 0.463, (1.713, 53.94)),
    (-169.438, 0.05, None),  # 5
    (10.773, 0.599, (1.5346, 56.07)),
    (-17.888, 0.893, None),
    (-43.899, 0.21, (1.6613, 20.37)),
    (15.225, 0.098, None),
    (-4.695, 0.624, (1.5346, 56.07)),  # 10
    (-0.999, 0.05, None),
    (1189.027, 0.3, (1.5346, 56.07)),
    (4.037, 0.05, None),
    (2.682, 0.316, (1.5352, 56.12)),
    (0.896, 0.526, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.2395, -4.8079e-02, 3.3474e-02, -1.1515e-02, -2.2387e-02, 4.0375e-02, -2.2152e-02, 3.4604e-03),
    3: (-5.9123, -3.7933e-02, 1.7505e-03, 1.525e-02, -8.0256e-03, -3.0486e-03, 1.6338e-02, -8.5787e-03),
    4: (-2.2072, -6.6472e-02, 3.7659e-02, -2.0686e-02, -1.1636e-03, 2.6454e-03, -2.2051e-04, -1.3904e-04),
    5: (0.0, 2.5756e-03, 5.3524e-03, -2.9133e-03, 6.8518e-04, -6.0597e-03, 2.3275e-03, -4.4708e-05),
    6: (0.0, 9.2534e-03, 3.1795e-03, 5.0333e-03, 2.9474e-04, -9.4727e-04, -1.0805e-05, -6.5766e-08),
    7: (128.64, -2.6488e-02, -1.0415e-02, -2.4717e-03, -1.0122e-05, 5.3071e-04, 1.2593e-05, 6.5275e-06),
    8: (0.0, -1.3784e-01, 2.7449e-02, -2.3164e-02, 1.002e-02, -1.1706e-03, -8.6767e-05, -5.7574e-05),
    9: (0.0, -1.002e-01, 1.1696e-02, 4.8928e-04, -2.6999e-05, 3.3962e-04, 2.425e-04, -6.4734e-06),
    10: (-95.419, -3.2102e-02, 1.6275e-02, -6.3066e-03, 4.4266e-04, -2.0078e-04, -5.4974e-05, -8.672e-06),
    11: (-4.5963, -4.9269e-02, 3.2328e-02, -2.5214e-03, -5.3679e-04, -1.3868e-04, -4.7408e-06, -3.6017e-07),
    12: (0.0, -3.5894e-02, 4.6608e-03, 5.6007e-06, -7.2752e-05, -3.6413e-05, 1.075e-05, -4.4821e-07),
    13: (-0.90999, -1.8677e-02, -3.5926e-03, 2.0701e-04, 1.3572e-05, -8.2684e-06, 1.2e-06, 0.0),
    14: (-7.7975, -3.256e-02, 7.5546e-04, 3.4801e-04, 3.6386e-05, -1.8235e-06, -5.2631e-07, -9.9542e-08),
    15: (-5.0687, -4.004e-02, 5.3533e-03, -2.5807e-04, -1.9172e-06, 1.8997e-06, -1.2333e-07, -2.2004e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268023B1/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
