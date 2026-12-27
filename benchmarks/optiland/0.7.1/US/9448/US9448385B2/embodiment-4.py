"""US9448385B2/embodiment-4: miniature camera lens, 6 elements, 4.2 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.32, None),  # 1: stop
    (1.764, 0.652, (1.572, 54.5)),
    (-217.526, 0.069, None),
    (-15.967, 0.24, (1.633, 23.4)),
    (4.515, 0.405, None),  # 5
    (12.096, 0.444, (1.607, 26.6)),
    (-23.625, 0.275, None),
    (-2.947, 0.818, (1.555, 55)),
    (-1.562, 0.05, None),
    (3.292, 0.349, (1.607, 26.6)),  # 10
    (1.719, 0.401, None),
    (3.33, 0.548, (1.555, 55)),
    (1.698, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.351, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.22999, -9.0977e-03, 3.2463e-02, -8.968e-02, 1.0722e-01, -5.9668e-02, 6.6019e-03, 0.0),
    3: (-10.0, -1.1197e-02, -6.4799e-02, 2.5323e-01, -3.6225e-01, 2.0672e-01, -4.2545e-02, 0.0),
    4: (3.0, -1.856e-02, -1.7301e-02, 2.7812e-01, -4.8153e-01, 3.3326e-01, -7.7692e-02, 0.0),
    5: (-7.1362, -7.9207e-04, 1.8083e-02, 8.495e-02, -1.4699e-01, 7.3024e-02, 1.6523e-02, 0.0),
    6: (-1.0, -1.3379e-01, 2.3793e-01, -1.0427e+00, 2.1699e+00, -2.6051e+00, 1.6304e+00, -3.9106e-01),
    7: (-1.0, -8.0079e-02, 1.2832e-01, -3.7413e-01, 5.385e-01, -4.5273e-01, 2.0713e-01, -3.6385e-02),
    8: (-3.1591, 3.9653e-03, 5.3956e-02, -4.0851e-02, 1.5224e-02, -1.9755e-03, -8.1107e-05, 0.0),
    9: (-1.9709, 1.708e-02, -9.3904e-03, 1.3557e-03, 1.8178e-02, -1.352e-02, 3.6934e-03, -3.6323e-04),
    10: (-3.8639, -1.0241e-01, 2.4761e-02, -1.0087e-02, 1.4849e-03, -1.1813e-04, 3.4229e-05, 0.0),
    11: (-7.387, -5.1948e-02, 3.6583e-03, 4.0538e-03, -3.3445e-03, 1.1221e-03, -1.6824e-04, 9.3141e-06),
    12: (-1.2293, -2.0811e-01, 8.7805e-02, -2.3752e-02, 4.8686e-03, -6.9359e-04, 5.7699e-05, -2.0571e-06),
    13: (-6.0952, -1.063e-01, 4.6673e-02, -1.6421e-02, 4.0564e-03, -6.1875e-04, 5.1247e-05, -1.7407e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-4")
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
