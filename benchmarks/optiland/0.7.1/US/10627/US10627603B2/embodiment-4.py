"""US10627603B2/embodiment-4: miniature camera lens, 6 elements, 7.28 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.28 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.151, 0.701, (1.544, 55.9)),  # 1
    (6.147, 0.314, None),
    (12.507, 0.46, (1.544, 55.9)),
    (-7.186, -0.116, None),
    (INF, 0.228, None),  # 5: stop
    (5.314, 0.243, (1.669, 19.5)),
    (2.408, 1.989, None),
    (15.375, 0.487, (1.634, 23.8)),
    (11.555, 0.461, None),
    (-10.045, 0.23, (1.544, 55.9)),  # 10
    (3.189, 0.266, None),
    (5.272, 0.734, (1.669, 19.5)),
    (7.083, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.248, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.17189, -3.9649e-03, 5.0297e-04, -4.1386e-05, -1.0982e-04, 7.8388e-06, 0.0, 0.0),
    2: (-14.522, -1.3616e-04, 8.3312e-03, -1.5784e-03, -1.749e-05, 7.8784e-06, 0.0, 0.0),
    3: (42.331, 2.387e-04, 1.6242e-02, -8.6983e-03, 2.2268e-03, -4.5114e-04, -6.6587e-05, 0.0),
    4: (-16.19, 1.6275e-02, -7.098e-03, 2.2607e-03, -1.3986e-03, 8.8067e-05, -7e-06, 0.0),
    6: (-90.0, 1.2971e-03, -5.543e-02, 9.1328e-02, -6.3676e-02, 2.2924e-02, -3.2797e-03, 0.0),
    7: (-1.9892, -6.6618e-02, 3.9864e-02, 1.9112e-02, -2.1009e-02, 7.3452e-03, 0.0, 0.0),
    8: (90.0, -6.3586e-02, -2.6417e-02, 1.1011e-02, -8.1911e-03, 1.9738e-03, 0.0, 0.0),
    9: (-90.0, -7.1644e-02, 2.7155e-02, -5.4729e-02, 3.8779e-02, -1.3038e-02, 2.0304e-03, -1.0724e-04),
    10: (26.224, -1.5979e-01, 5.4826e-02, 9.9666e-03, -2.4199e-02, 1.4957e-02, -4.3325e-03, 4.6926e-04),
    11: (-10.085, -1.1501e-01, 4.7571e-02, -6.475e-03, -1.815e-03, 8.473e-04, -1.3256e-04, 7.8561e-06),
    12: (2.1165, -1.0922e-01, 9.126e-02, -5.0998e-02, 1.5153e-02, -2.4171e-03, 1.9905e-04, -6.7076e-06),
    13: (-14.961, -1.8741e-01, 1.3711e-01, -5.6956e-02, 1.2836e-02, -1.5618e-03, 9.7623e-05, -2.4935e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-4")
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
