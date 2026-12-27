"""US10444471B2/embodiment-10: miniature camera lens, 7 elements, 5.55 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.55 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.638, None),  # 1: stop
    (1.91, 0.942, (1.545, 56)),
    (-13.93, 0.02, None),
    (29.362, 0.12, (1.614, 26)),
    (2.347, 0.398, None),  # 5
    (2.878, 0.42, (1.582, 30.2)),
    (4.009, 1.372, None),
    (9.614, 0.134, (1.584, 28.2)),
    (-22.682, 0.017, None),
    (11.309, 0.464, (1.614, 26)),  # 10
    (6.072, 0.583, None),
    (15.152, 0.467, (1.582, 30.2)),
    (2.481, 0.118, None),
    (31.62, 0.145, (1.669, 19.5)),
    (-92.259, 0.3, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.31013, 2.1881e-03, 3.561e-03, -5.1948e-03, 5.8231e-03, -3.0208e-03, 6.6089e-04, 0.0),
    3: (81.962, -1.6443e-02, 4.8906e-02, -3.5229e-02, 1.0993e-02, 5.2297e-04, -6.6536e-04, 0.0),
    4: (90.0, -4.1687e-02, 9.1543e-02, -8.455e-02, 4.0337e-02, -8.206e-03, -2.7827e-05, 0.0),
    5: (-6.2037, 3.6526e-02, 3.9555e-02, -2.9674e-02, 5.0454e-03, 1.1503e-02, -5.5157e-03, 0.0),
    6: (-27.056, 7.2653e-02, -1.3816e-01, 1.7035e-01, -1.2203e-01, 5.4797e-02, -9.9734e-03, 0.0),
    7: (-45.778, 1.2319e-02, -7.2921e-02, 8.1958e-02, -4.0077e-02, 7.9919e-03, 2.1191e-03, 0.0),
    8: (-90.0, -7.9036e-02, -1.475e-02, 2.0815e-02, -5.7094e-03, -2.0883e-04, 0.0, 0.0),
    9: (69.967, 3.043e-03, 1.3545e-02, -6.403e-03, 6.776e-03, -2.3282e-03, 0.0, 0.0),
    10: (29.185, 7.2177e-03, 2.3074e-02, -3.3748e-02, 1.5334e-02, -2.2553e-03, 0.0, 0.0),
    11: (-81.172, -4.902e-02, -1.5699e-02, 1.4764e-02, -7.824e-03, 1.958e-03, 0.0, 0.0),
    12: (78.857, -2.0603e-01, 7.8691e-02, -2.2819e-02, 1.0142e-02, -7.824e-03, 3.318e-03, -5.0404e-04),
    13: (-1.8865, -1.6607e-01, 6.5637e-02, -2.2293e-02, 3.686e-03, 4.554e-05, -8.2339e-05, 5.1111e-06),
    14: (34.255, -1.3542e-02, 5.1778e-03, 1.0369e-02, -1.0762e-02, 4.3924e-03, -8.3901e-04, 6.1958e-05),
    15: (-82.36, -3.8778e-02, 4.2051e-02, -8.5547e-03, -4.0461e-03, 2.7258e-03, -5.889e-04, 4.5467e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-10")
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
