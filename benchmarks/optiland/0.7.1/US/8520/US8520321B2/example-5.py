"""US8520321B2/example-5: miniature camera lens, 4 elements, 3.65 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.8233, 0.693, (1.535, 56.3)),
    (-4.1288, 0.04, None),
    (-500.0, 0.358, (1.614, 25.6)),
    (2.47578, 0.64, None),  # 5
    (-3.2849, 0.825, (1.535, 56.3)),
    (-1.30941, 0.168, None),
    (1.9103, 0.51, (1.535, 56.3)),
    (0.86879, 0.32, None),
    (INF, 0.1, (1.52, 64.2)),  # 10
    (INF, 0.869, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    2: (0.038314, 0.0, -2.7578e-02, 0.0, -5.0031e-02, 0.0, 3.1035e-02, 0.0, -7.1997e-02, 0.0, -1.7014e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (10.0, 0.0, -4.5318e-02, 0.0, -5.561e-03, 0.0, 2.9465e-02, 0.0, -6.7444e-02, 0.0, 7.204e-03, 0.0, 0.0, 0.0, 5.236e-03, 0.0, -9.127e-03),
    4: (10.0, 1.364e-03, -3.8169e-02, -9.942e-03, 1.0372e-02, 3.895e-02, 6.8384e-02, -5.4937e-02, -4.696e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.059076, 1.2146e-02, -1.2496e-02, 5.0716e-02, -2.8342e-02, -2.9583e-02, 5.4934e-02, 3.9989e-02, -3.2443e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (5.87537, 4.2328e-02, 4.7381e-02, -8.2226e-02, 1.2471e-02, 1.5907e-02, 7.596e-03, 4.044e-03, -1.3424e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.19101, -2.072e-03, -6.053e-02, 8.4497e-02, -1.26169e-01, 6.5231e-02, -3.539e-03, 1.2507e-02, -8.258e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.0, -5.113e-02, -1.63644e-01, 7.5441e-02, -1.1874e-02, 1.5844e-02, 3.14e-04, -5.091e-03, 1.183e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.55669, -4.8618e-02, -1.71256e-01, 1.60526e-01, -4.4371e-02, -1.1498e-02, 8.629e-03, -1.614e-03, 1.24e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520321B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
