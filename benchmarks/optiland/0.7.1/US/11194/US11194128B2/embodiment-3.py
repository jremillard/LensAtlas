"""US11194128B2/embodiment-3: wide-angle lens, 7 elements, 3.56 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.56 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.392, 0.358, (1.545, 56.1)),  # 1
    (2.53, 0.157, None),
    (4.935, 0.263, (1.669, 19.4)),
    (7.16, 0.086, None),
    (INF, 0.113, None),  # 5: stop
    (-10.841, 0.518, (1.544, 55.9)),
    (-1.996, -0.117, None),
    (INF, 0.147, None),
    (5.209, 0.3, (1.669, 19.4)),
    (2.929, 0.286, None),  # 10
    (29.199, 0.468, (1.598, 29.2)),
    (6.263, 0.298, None),
    (-3.004, 1.286, (1.544, 55.9)),
    (-1.086, 0.03, None),
    (2.76, 0.871, (1.617, 24.9)),  # 15
    (1.124, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0062, 8.2438e-03, -2.0641e-02, 1.0801e-02, -1.1982e-02, -3.2742e-03, 2.9656e-03, 0.0, 0.0, 0.0),
    2: (-0.74245, -8.8256e-03, -6.1025e-02, 5.4286e-02, -1.212e-01, 9.1926e-02, -2.0587e-02, 0.0, 0.0, 0.0),
    3: (-22.211, -3.0586e-02, 9.926e-03, -1.5952e-01, 3.616e-01, -3.3517e-01, 1.2041e-01, 0.0, 0.0, 0.0),
    4: (62.842, -6.2785e-02, -5.7709e-02, 1.4266e-03, 3.5189e-01, -6.4007e-01, 3.5426e-01, 0.0, 0.0, 0.0),
    6: (-6.4201, -4.8704e-02, -1.2191e-01, 3.2862e-01, -9.4174e-01, 1.3657e+00, -7.7564e-01, 0.0, 0.0, 0.0),
    7: (0.62244, -4.6713e-02, -4.8963e-02, 6.8309e-02, -1.5679e-01, 1.9939e-01, -1.0685e-01, 0.0, 0.0, 0.0),
    9: (-20.615, -7.2688e-02, -2.513e-02, -4.7808e-02, 1.2204e-01, -1.1989e-01, 5.1694e-02, -7.164e-03, 0.0, 0.0),
    10: (-7.9023, -3.5725e-02, 1.5861e-02, -5.4684e-02, 7.6151e-02, -5.0937e-02, 1.6856e-02, -2.2368e-03, 0.0, 0.0),
    11: (72.311, -1.3653e-01, 1.3137e-01, -1.6305e-01, 1.7242e-01, -9.7913e-02, 2.7336e-02, -3.0011e-03, 0.0, 0.0),
    12: (-8.1003, -1.0952e-01, 6.4224e-02, -4.4581e-02, 2.171e-02, -9.0912e-03, 2.5597e-03, -2.8465e-04, 0.0, 0.0),
    13: (-1.4133, 7.0592e-03, -1.0524e-03, -3.0786e-02, 7.8229e-02, -8.1924e-02, 4.3757e-02, -1.2568e-02, 1.8593e-03, -1.1176e-04),
    14: (-3.25, -1.2899e-01, 8.8476e-02, -6.0088e-02, 3.0368e-02, -1.0149e-02, 2.2874e-03, -3.1668e-04, 2.2095e-05, -4.9876e-07),
    15: (-0.64339, -6.3887e-02, 1.7265e-02, -4.767e-03, 9.0456e-04, -9.0816e-05, -1.6403e-06, 1.3551e-06, -1.1543e-07, 3.0984e-09),
    16: (-4.1609, -3.0878e-02, 1.0648e-02, -3.106e-03, 6.2585e-04, -8.278e-05, 6.9434e-06, -3.5394e-07, 9.9645e-09, -1.1823e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194128B2/embodiment-3")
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
