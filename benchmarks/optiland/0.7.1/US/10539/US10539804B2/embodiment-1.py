"""US10539804B2/embodiment-1: miniature camera lens, 5 elements, 3.9 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.351, None),  # 1: stop
    (1.434, 0.627, (1.545, 56.1)),
    (7.017, 0.075, None),
    (11.905, 0.23, (1.66, 20.4)),
    (3.23, 0.176, None),  # 5
    (INF, 0.173, None),
    (25.368, 0.334, (1.566, 37.4)),
    (-200.0, 0.504, None),
    (-6.63, 0.551, (1.544, 56)),
    (-1.377, 0.533, None),  # 10
    (-2.599, 0.34, (1.544, 56)),
    (2.444, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.087708, 4.2185e-03, -1.0722e-02, 1.0134e-01, -2.8109e-01, 3.3367e-01, -1.59e-01, 0.0),
    3: (-42.074, -1.6384e-01, 2.8299e-01, -2.0133e-01, -4.0737e-03, 7.7646e-03, 0.0, 0.0),
    4: (7.9293, -2.6008e-01, 6.6482e-01, -6.7146e-01, 3.0151e-01, -4.2762e-02, 0.0, 0.0),
    5: (-7.0051, -9.3578e-02, 4.6345e-01, -4.0513e-01, 1.165e-01, 1.0293e-01, 0.0, 0.0),
    7: (48.844, -2.2593e-01, -7.7557e-02, 3.132e-01, -6.2329e-01, 3.7296e-01, 0.0, 0.0),
    8: (-99.0, -1.9162e-01, 4.9255e-02, -2.6034e-01, 4.9982e-01, -5.0712e-01, 2.1081e-01, 0.0),
    9: (-18.68, -5.7622e-02, -1.3742e-02, 5.1328e-03, -3.1514e-02, 2.7153e-02, -5.7762e-03, 0.0),
    10: (-6.867, -1.9899e-01, 2.6722e-01, -2.6995e-01, 1.8174e-01, -6.9834e-02, 1.395e-02, -1.1346e-03),
    11: (-5.0992, -1.025e-01, 6.5106e-02, -2.1488e-02, 4.9743e-03, -7.6675e-04, 6.7745e-05, -2.5483e-06),
    12: (-17.75, -7.401e-02, 3.3794e-02, -1.1982e-02, 2.6579e-03, -3.735e-04, 3.0931e-05, -1.1185e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539804B2/embodiment-1")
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
