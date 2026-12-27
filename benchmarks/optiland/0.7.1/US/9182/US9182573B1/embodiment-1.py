"""US9182573B1/embodiment-1: wide-angle lens, 5 elements, 2.803 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.803 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.033, 0.37, (1.533, 55.7)),  # 1: stop
    (3.998, 0.14, None),
    (2.171, 0.22, (1.65, 21.4)),
    (2.095, 0.19, None),
    (-150.0, 0.71, (1.533, 55.7)),  # 5
    (-1.547, 0.39, None),
    (-0.46, 0.23, (1.65, 21.4)),
    (-0.763, 0.03, None),
    (0.83, 0.73, (1.533, 55.7)),
    (1.136, 0.46, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.8787, -4.9592e-02, 2.2252e-02, -9.8445e-02, -5.5987e-02, 3.3592e-01, -4.0937e-01, 0.0),
    2: (-14.104, -1.7055e-01, 2.0936e-01, -6.1239e-01, 8.6595e-01, -6.8138e-01, -1.8464e-01, 2.0777e-01),
    3: (2.8477, -3.8452e-01, -3.8061e-02, 6.6957e-02, -8.145e-01, 1.5779e+00, -1.4622e+00, 0.0),
    4: (-11.827, -7.6841e-02, -2.2596e-01, 1.5018e-01, 2.6363e-02, -1.9741e-01, 8.4767e-02, 0.0),
    5: (-50.0, -7.6257e-02, -6.5637e-02, -2.776e-04, -1.4499e-01, 2.0014e-01, -5.2435e-02, 1.9649e-04),
    6: (-6.9746, -3.1698e-01, 1.4708e-01, -2.3439e-01, 3.1881e-01, -2.6104e-01, 8.9314e-02, 1.5282e-03),
    7: (-3.3234, -3.8208e-01, 2.8458e-01, -4.2538e-02, 3.9228e-02, -9.2176e-02, 3.4781e-02, 2.1598e-03),
    8: (-3.8577, -2.2762e-01, 1.6513e-01, 3.3499e-02, -7.5497e-02, 2.2883e-02, 9.4024e-04, 0.0),
    9: (-6.2988, -3.169e-02, -3.6603e-02, 1.2488e-02, -1.2872e-03, -5.0974e-04, 1.4618e-04, 0.0),
    10: (-4.0284, -2.3734e-02, -1.2984e-02, 7.3857e-03, -1.9162e-03, 2.3328e-04, -1.1149e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182573B1/embodiment-1")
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
