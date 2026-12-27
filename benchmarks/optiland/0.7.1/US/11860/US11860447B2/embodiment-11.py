"""US11860447B2/embodiment-11: camera lens, 5 elements, 10.01 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.01 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.233, None),  # 1: stop
    (2.742, 2.177, (1.545, 56.1)),
    (-8.454, 0.081, None),
    (6.428, 0.325, (1.639, 23.5)),
    (2.251, 2.71, None),  # 5
    (100.0, 0.335, (1.544, 56)),
    (3.192, -0.1, None),
    (INF, 0.533, None),
    (-38.562, 0.385, (1.686, 18.4)),
    (-10.353, 0.554, None),  # 10
    (-6.544, 0.867, (1.686, 18.4)),
    (-4.986, 0.462, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-0.33407, 1.5038e-03, 1.7118e-04, -2.9774e-04, 1.8596e-04, -5.5815e-05, 8.3883e-06, -5.5472e-07, 2.9901e-09, 0.0, 0.0, 0.0),
    3: (0.0, -1.69e-02, 2.1152e-02, -1.0271e-02, 2.8565e-03, -4.6992e-04, 4.1948e-05, -1.5726e-06, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.0682e-01, 6.3344e-02, -1.7224e-02, -1.2209e-03, 2.5024e-03, -7.8115e-04, 1.0837e-04, -5.8104e-06, 0.0, 0.0, 0.0),
    5: (-13.133, 2.829e-02, -5.8219e-02, 7.829e-02, -5.4822e-02, 2.206e-02, -4.7505e-03, 4.2947e-04, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.4612e-01, -2.9212e-02, 1.2786e-01, -1.49e-01, 8.8353e-02, -2.6064e-02, 3.0544e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-4.9052, -9.2295e-02, -1.1457e-01, 2.824e-01, -3.0723e-01, 1.8518e-01, -6.417e-02, 1.2029e-02, -9.3972e-04, 0.0, 0.0, 0.0),
    9: (0.0, 3.4977e-02, -1.5835e-01, 9.3504e-02, 1.1812e-01, -2.4043e-01, 1.7626e-01, -6.9074e-02, 1.4495e-02, -1.2749e-03, 0.0, 0.0),
    10: (0.0, 3.4727e-02, -1.4132e-01, 8.8863e-02, 6.761e-02, -1.3984e-01, 9.5851e-02, -3.5733e-02, 7.7121e-03, -9.0241e-04, 4.4031e-05, 0.0),
    11: (0.0, 2.4611e-02, -6.0725e-02, 3.0701e-02, 1.9841e-02, -3.1527e-02, 1.7611e-02, -5.5953e-03, 1.0997e-03, -1.3268e-04, 9.0315e-06, -2.6618e-07),
    12: (-8.0187, -8.3579e-03, -1.2688e-02, 1.6572e-03, 6.0838e-03, -4.4759e-03, 1.5138e-03, -2.9216e-04, 3.2879e-05, -1.9953e-06, 5.0087e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11860447B2/embodiment-11")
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
