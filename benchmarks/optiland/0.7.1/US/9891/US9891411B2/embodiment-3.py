"""US9891411B2/embodiment-3: miniature camera lens, 5 elements, 3.314 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.314 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.631731507, 0.546, (1.515, 56.55)),
    (9.41378194, 0.0, None),
    (INF, 0.235, None),
    (3.954634241, 0.2, (1.642, 22.46)),  # 5
    (2.526711134, 0.115, None),
    (7.306484962, 0.402, (1.545, 55.96)),
    (-19.12523283, 0.474, None),
    (-2.92450708, 0.636, (1.545, 55.96)),
    (-0.857664569, 0.1, None),  # 10
    (2.717930148, 0.5, (1.545, 55.96)),
    (0.816810393, 0.676, None),
    (INF, 0.42, (1.517, 23.89)),
    (INF, 0.647, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-12.73623, 8.989139e-02, -1.685746e-01, 2.067949e-01, -2.656517e-02, -4.156695e-01, 5.310049e-01, -2.158551e-01, 5.170214e-05),
    3: (-89.94571, -8.801787e-02, 1.635415e-02, -9.136509e-02, 9.646675e-03, 1.082133e-01, -1.09454e-01, 2.8468e-02, 0.0),
    5: (-89.99827, -5.326987e-02, -1.648141e-01, -2.914127e-01, 9.517212e-01, -1.090863e+00, 6.084599e-01, -1.43514e-01, 0.0),
    6: (-33.99433, -5.112677e-02, 2.679107e-01, -1.032026e+00, 1.686469e+00, -1.413579e+00, 5.891591e-01, -9.801667e-02, 0.0),
    7: (-13.8506, -2.65145e-01, 7.865662e-01, -1.385025e+00, 1.545862e+00, -1.047634e+00, 3.862245e-01, -5.868262e-02, 0.0),
    8: (-90.0, -2.132429e-01, 3.665884e-01, -5.799663e-01, 6.637889e-01, -4.761364e-01, 1.88614e-01, -3.048199e-02, 0.0),
    9: (0.8398264, -2.294133e-01, 4.082066e-01, -6.314968e-01, 6.45045e-01, -3.632296e-01, 1.074678e-01, -1.332057e-02, 0.0),
    10: (-1.96505, -2.604434e-02, -1.996553e-02, 2.531427e-02, -7.32426e-02, 8.400426e-02, -3.363325e-02, 4.46864e-03, 0.0),
    11: (-89.99948, 9.161303e-02, -1.102602e-01, 5.756599e-02, -1.796686e-02, 3.201352e-03, -2.959279e-04, 1.101537e-05, 0.0),
    12: (-5.01402, -1.294124e-02, -7.145686e-03, 3.991763e-03, -1.021783e-03, 1.335029e-04, -8.605652e-06, 2.103133e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9891411B2/embodiment-3")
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
