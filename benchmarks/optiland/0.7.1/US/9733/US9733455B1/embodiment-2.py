"""US9733455B1/embodiment-2: wide-angle lens, 6 elements, 0.95 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.95 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.103, 0.389, (1.544, 55.9)),  # 1
    (0.581, 0.764, None),
    (0.636, 0.26, (1.66, 20.4)),
    (0.594, 0.35, None),
    (INF, 0.082, None),  # 5: stop
    (2.875, 0.618, (1.544, 55.9)),
    (-1.001, 0.1, None),
    (1.741, 0.23, (1.66, 20.4)),
    (1.064, 0.075, None),
    (2.629, 1.049, (1.544, 55.9)),  # 10
    (-0.773, 0.05, None),
    (-2.731, 0.307, (1.66, 20.4)),
    (20.976, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.283, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.8672, 1.6007e-01, -1.0465e-01, 4.1639e-02, -1.076e-02, 2.7808e-03, -5.7982e-04, 5.4062e-05),
    2: (-0.83414, -2.0898e-02, 5.1988e-01, -1.0078e+00, -2.2874e-01, 1.0726e+00, -6.363e-01, 1.1991e-01),
    3: (-0.39848, -2.1731e-01, 2.4462e-01, -7.5333e-01, -4.3216e+00, 3.1027e+00, 0.0, 0.0),
    4: (0.19985, -4.5124e-01, 3.8965e+00, -2.2181e+01, 6.547e+01, 0.0, 0.0, 0.0),
    6: (-2.9148, 1.0968e-01, -4.4885e-01, 3.1892e-01, 5.4522e-01, 0.0, 0.0, 0.0),
    7: (0.29185, -1.1989e+00, 5.2796e+00, -1.0311e+01, 7.9534e+00, 0.0, 0.0, 0.0),
    8: (1.6414, -2.3478e+00, 6.3283e+00, -8.9849e+00, 4.9135e+00, 0.0, 0.0, 0.0),
    9: (-9.9751, -5.3745e-01, 4.309e-01, 1.3778e+00, -3.0169e+00, 2.2967e+00, -6.0022e-01, 0.0),
    10: (5.7756, -2.1354e-01, 1.0844e+00, -5.8604e+00, 1.4511e+01, -1.9086e+01, 1.3168e+01, -3.7894e+00),
    11: (-2.2789, 2.2092e-02, 1.7084e-01, 3.6064e+00, -1.2321e+01, 1.5589e+01, -9.1162e+00, 2.093e+00),
    12: (-22.653, -5.4554e-01, 3.0859e+00, -6.9265e+00, 8.994e+00, -7.7872e+00, 3.8229e+00, -7.5874e-01),
    13: (-1.0, -2.4684e-02, 6.0143e-01, -1.2929e+00, 1.1822e+00, -5.7131e-01, 1.4321e-01, -1.4685e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733455B1/embodiment-2")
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
