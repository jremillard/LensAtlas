"""US10459199B2/embodiment-1: wide-angle lens, 5 elements, 1.63 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.63 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (28.126, 0.711, (1.73, 54.7)),
    (2.918, 1.359, None),
    (-8.841, 2.058, (1.65, 21.4)),
    (-3.874, 0.657, None),  # 5
    (INF, 0.295, None),  # 6: stop
    (3.066, 1.411, (1.544, 56)),
    (-1.681, 0.274, None),
    (-0.532, 0.469, (1.65, 21.4)),
    (-1.143, 0.035, None),  # 10
    (1.421, 1.083, (1.544, 56)),
    (88.786, 0.586, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.624, None),
    (INF, 0.4, (1.517, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-8.1978, 1.7458e-03, -1.8388e-03, 2.0937e-04, 4.1645e-06, -3.5915e-06, 3.3508e-07),
    5: (-14.373, -1.6509e-02, 2.3696e-03, 2.6542e-04, -8.9985e-05, -3.3684e-05, 1.0025e-05),
    7: (-20.99, 9.6891e-02, -1.0359e-01, 1.2083e-01, -1.7708e-01, 1.5879e-01, -7.0795e-02),
    8: (-3.1654, -1.0692e-01, 5.1913e-02, -8.0712e-02, 2.1738e-02, 1.6455e-02, -8.4674e-03),
    9: (-2.1905, -1.3549e-01, 2.2408e-01, -1.4102e-01, 3.2205e-02, -3.3287e-03, 2.647e-03),
    10: (-4.1966, -4.5439e-02, 6.1835e-02, 2.9151e-03, -2.2867e-03, -3.5513e-03, 1.2338e-03),
    11: (-5.944, -4.3392e-03, 8.1752e-03, -5.6496e-03, 1.219e-03, -1.655e-05, -2.785e-05),
    12: (-500.0, 2.9289e-02, -1.0433e-02, 8.8123e-04, -1.067e-04, 3.4525e-05, -7.4684e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10459199B2/embodiment-1")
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
