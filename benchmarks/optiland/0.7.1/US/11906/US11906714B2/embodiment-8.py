"""US11906714B2/embodiment-8: wide-angle lens, 7 elements, 2.1 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.1 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.0, 0.481, (1.545, 56.1)),  # 1
    (1.406, 0.745, None),
    (2.712, 0.815, (1.639, 23.5)),
    (5.018, 0.204, None),
    (INF, -0.043, None),  # 5: stop
    (2.501, 0.55, (1.545, 56.1)),
    (-4.745, -0.057, None),
    (INF, 0.184, None),
    (5.113, 0.548, (1.544, 56)),
    (-3.458, 0.085, None),  # 10
    (-2.095, 0.37, (1.66, 20.4)),
    (25.284, 0.045, None),
    (INF, 0.128, None),
    (3.058, 0.751, (1.544, 56)),
    (-10.413, 0.03, None),  # 15
    (1.32, 0.697, (1.544, 56)),
    (1.098, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (99.0, 4.1994e-02, -1.6491e-02, 5.1035e-03, -9.9285e-04, 1.0493e-04, -4.3971e-06, 0.0, 0.0, 0.0),
    2: (-1.0, 7.5831e-02, 1.1899e-02, 1.8264e-02, -5.2336e-02, 6.1673e-02, -2.2254e-02, 0.0, 0.0, 0.0),
    3: (0.0, -5.5736e-02, 1.8464e-02, -3.5185e-02, 4.6832e-02, -4.2298e-02, 1.2753e-02, 0.0, 0.0, 0.0),
    4: (-33.989, -4.0005e-02, 2.5789e-01, -1.1971e+00, 3.8858e+00, -6.1653e+00, 3.9442e+00, 0.0, 0.0, 0.0),
    6: (0.0, -1.2687e-01, 5.2101e-01, -3.5854e+00, 1.3911e+01, -3.0597e+01, 3.4137e+01, -1.4862e+01, 0.0, 0.0),
    7: (15.094, -3.9432e-01, 3.3158e-01, -4.3218e-01, 6.1646e-01, 6.6726e-02, -1.7743e+00, 1.4428e+00, 0.0, 0.0),
    9: (0.0, -3.7918e-01, 9.832e-02, -3.6794e-01, 1.9524e+00, -2.8014e+00, 1.2385e+00, 4.2866e-02, 0.0, 0.0),
    10: (0.0, 2.4951e-02, -2.0879e-01, -2.2077e+00, 7.318e+00, -9.7235e+00, 5.9386e+00, -1.3659e+00, 0.0, 0.0),
    11: (2.6797, 3.4985e-02, 4.0745e-01, -3.2597e+00, 8.5807e+00, -1.0818e+01, 6.4363e+00, -1.4089e+00, 0.0, 0.0),
    12: (0.0, -1.1491e-01, -5.921e-02, 4.2706e-01, -5.5321e-01, 3.4145e-01, -1.0257e-01, 1.186e-02, 0.0, 0.0),
    14: (0.0, 1.4238e-01, -6.4811e-01, 1.2372e+00, -1.5157e+00, 1.2134e+00, -6.3303e-01, 2.076e-01, -3.8843e-02, 3.1555e-03),
    15: (0.0, 1.7643e-01, -5.2149e-01, 9.4345e-01, -1.0122e+00, 6.6109e-01, -2.707e-01, 6.8216e-02, -9.6627e-03, 5.8671e-04),
    16: (-1.0, -2.4863e-01, -1.2932e-01, 3.711e-01, -3.1394e-01, 1.3494e-01, -3.1785e-02, 4.0073e-03, -2.352e-04, 3.8887e-06),
    17: (-1.0, -2.9818e-01, 1.3768e-01, -3.5308e-02, -5.0686e-04, 3.1769e-03, -9.5906e-04, 1.3817e-04, -1.0111e-05, 3.0116e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11906714B2/embodiment-8")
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
