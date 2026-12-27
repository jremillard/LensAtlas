"""US10330891B2/embodiment-2: miniature camera lens, 6 elements, 2.85 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.85 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.587, 0.41, (1.544, 55.9)),  # 1
    (2.866, 0.139, None),
    (INF, 0.066, None),  # 3: stop
    (100.0, 0.341, (1.544, 55.9)),
    (-2.729, 0.039, None),  # 5
    (-6.539, 0.245, (1.66, 20.4)),
    (6.334, 0.115, None),
    (1.646, 0.27, (1.544, 55.9)),
    (2.075, 0.374, None),
    (-1.593, 0.825, (1.544, 55.9)),  # 10
    (-0.699, 0.04, None),
    (2.986, 0.596, (1.639, 23.5)),
    (0.825, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.226, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.0060216, -6.0877e-03, -7.8322e-02, 1.8561e-01, -4.3665e-01, 2.5036e-01, 0.0, 0.0),
    2: (-41.194, 1.4026e-01, -3.7638e-01, 1.3267e-02, 3.2456e-01, 0.0, 0.0, 0.0),
    4: (28.63, -1.4643e-01, -2.3012e-02, -3.2438e-01, 7.102e-01, 0.0, 0.0, 0.0),
    5: (-3.029, 4.0501e-02, -1.2263e+00, 2.6001e+00, -2.7647e+00, 1.1124e+00, 0.0, 0.0),
    6: (-80.646, 1.4281e-01, -7.6316e-01, 7.1938e-02, 1.7924e+00, -2.5682e+00, 0.0, 0.0),
    7: (-42.57, -1.7363e-01, 8.6569e-01, -2.7291e+00, 4.2459e+00, -3.6142e+00, 1.3085e+00, 0.0),
    8: (-27.75, 2.3826e-02, -9.2614e-01, 2.2116e+00, -3.2957e+00, 2.4462e+00, -6.594e-01, 0.0),
    9: (-25.016, 5.7401e-02, -4.3257e-01, 6.1584e-01, -5.2471e-01, 2.2381e-01, -3.8801e-02, 0.0),
    10: (-0.59725, -7.4731e-02, 6.286e-01, -1.7354e+00, 2.7403e+00, -2.3844e+00, 1.0478e+00, -1.8032e-01),
    11: (-1.3625, 1.9348e-01, -2.8364e-01, 1.167e-01, 5.0526e-02, -1.0386e-01, 6.2737e-02, -1.2502e-02),
    12: (-89.787, 1.1273e-01, -1.6219e-01, 8.6218e-02, -2.2661e-02, 2.136e-03, 1.6677e-04, -3.2486e-05),
    13: (-6.5882, -1.7134e-03, -2.2336e-02, 1e-02, -2.0385e-03, 1.717e-04, -9.4418e-07, -4.2277e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-2")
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
