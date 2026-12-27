"""US11630289B2/embodiment-3: telephoto lens, 5 elements, 8.51 mm, f/4.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.51 / 4.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.472, 0.8, (1.545, 56.1)),  # 1
    (6.215, 0.074, None),
    (3.594, 0.9, (1.587, 28.3)),
    (1.729, 6.227, None),
    (5.206, 1.744, (1.544, 56)),  # 5
    (-12.633, -0.02, None),
    (INF, 5.056, None),  # 7: stop
    (-16.945, 1.0, (1.669, 19.5)),
    (7.666, 0.227, None),
    (-13.53, 1.0, (1.544, 56)),  # 10
    (-3.059, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.808, 8.5525e-04, -1.9241e-04, -4.1025e-06, -2.1704e-06, -3.8218e-08, 3.9027e-09, 1.2853e-09, 0.0),
    2: (-0.018716, 2.4496e-03, 1.8622e-04, -1.2454e-06, -6.3046e-06, -3.6511e-07, -6.7652e-08, -1.6299e-09, 1.3231e-09),
    3: (-2.2343, -8.662e-03, 1.7153e-03, -1.3819e-04, 3.253e-05, -1.3231e-05, 2.6463e-06, -2.8629e-07, 1.2491e-08),
    4: (-1.6674, -7.0849e-03, 1.0049e-03, -3.8075e-06, -3.8365e-05, 1.0204e-05, -1.3637e-06, 6.8695e-08, 0.0),
    5: (2.8397, -2.528e-03, -2.833e-05, -9.1157e-05, 3.6043e-05, -1.0256e-05, 1.4821e-06, -1.0046e-07, 1.4984e-08),
    6: (-80.494, -3.7709e-03, 1.4539e-03, -3.9902e-04, 1.1911e-04, -2.3765e-05, 2.8158e-06, -1.3604e-07, -1.466e-07),
    7: (-1.7406, -9.5186e-03, 2.7212e-03, -8.9803e-04, 2.409e-04, -8.0331e-05, 1.538e-05, -9.3673e-07, 0.0),
    8: (5.0, -1.8585e-02, -2.7613e-03, 2.4406e-03, -6.9649e-04, 1.0151e-04, -5.5754e-06, -1.0496e-07, 0.0),
    9: (-69.986, 1.3837e-02, -1.8018e-02, 6.7447e-03, -1.4084e-03, 1.593e-04, -7.3197e-06, -1.3832e-07, 0.0),
    10: (-62.362, 1.8408e-02, -9.7685e-03, 1.4557e-03, 3.3874e-04, -1.4676e-04, 1.9395e-05, -9.5792e-07, 0.0),
    11: (-5.2428, -1.2763e-02, 6.5829e-04, 1.6555e-03, -9.0256e-04, 2.5159e-04, -3.4681e-05, 1.8135e-06, 0.0),
    12: (-25.139, 1.226e-02, -2.1963e-02, 8.5705e-03, -1.2752e-03, -1.8003e-05, 1.611e-05, 0.0, 0.0),
    13: (-39.337, 9.0922e-03, -5.7658e-03, -4.1173e-03, 5.4841e-03, -1.9969e-03, 3.1274e-04, -1.8366e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11630289B2/embodiment-3")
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
