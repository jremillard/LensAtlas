"""US10908391B2/embodiment-5: miniature camera lens, 4 elements, 1.86 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.86 / 1.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.227, 0.368, (1.617, 23.5)),  # 1
    (1.258, 0.151, None),
    (INF, 0.06, None),  # 3: stop
    (1.298, 0.321, (1.617, 23.5)),
    (2.55, 0.266, None),  # 5
    (-2.831, 0.515, (1.617, 23.5)),
    (-1.049, 0.03, None),
    (1.071, 0.28, (1.617, 23.5)),
    (0.834, 0.46, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.0403, -3.6649e-03, -1.5499e-01, 9.0091e-01, -2.0181e+00, 2.0893e+00, -8.9426e-01, 0.0),
    2: (0.3744, -3.9389e-01, 4.6841e-01, -2.115e+00, 4.1062e+00, -4.3635e+00, 1.8396e+00, 0.0),
    4: (0.29706, 2.9577e-02, -2.0744e+00, 7.7134e+00, -2.0828e+01, 2.4197e+01, -1.0191e+01, 0.0),
    5: (-25.993, 4.1315e-01, -3.8351e-01, -1.1675e+00, 1.0605e+00, 1.2092e-02, -2.0403e-01, 0.0),
    6: (-13.044, 2.6756e-01, -1.0456e+00, 4.2181e+00, -6.1258e+00, 2.6884e+00, 1.451e+00, -1.2383e+00),
    7: (-1.6184, -2.7542e-01, 1.2985e+00, -2.1939e+00, -3.8297e-01, 7.6113e+00, -8.8737e+00, 3.0415e+00),
    8: (-1.0104, -9.9288e-01, 2.3112e+00, -5.197e+00, 7.5791e+00, -6.5088e+00, 2.9422e+00, -5.328e-01),
    9: (-2.0528, -6.2203e-01, 9.4791e-01, -1.2633e+00, 1.1692e+00, -6.7958e-01, 2.1136e-01, -2.6031e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
