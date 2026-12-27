"""US10379322B2/embodiment-8: miniature camera lens, 5 elements, 9.06 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.06 / 2.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.489, None),  # 1: stop
    (2.759, 0.8, (1.545, 56)),
    (16.977, 0.283, None),
    (-7.357, 0.297, (1.614, 26)),
    (2.897, 0.282, None),  # 5
    (INF, 0.132, None),
    (3.127, 0.726, (1.639, 23.5)),
    (-7.997, 0.04, None),
    (34.124, 0.649, (1.544, 56)),
    (-2.742, 0.04, None),  # 10
    (-153.846, 0.518, (1.584, 28.2)),
    (1.73, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 5.0, (1.517, 64.2)),  # 15
    (INF, 1.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30107, 2.6963e-03, 2.8908e-03, -3.1588e-03, 1.2513e-03, -2.8332e-04, 0.0, 0.0),
    3: (49.105, 6.8466e-03, -1.2867e-03, 1.6059e-03, -1.6728e-03, 2.3817e-04, 0.0, 0.0),
    4: (-98.738, -1.1635e-01, 1.4017e-01, -8.1544e-02, 2.6777e-02, -4.7155e-03, 3.4408e-04, 0.0),
    5: (-10.433, -1.229e-01, 1.305e-01, -5.3881e-02, 5.9499e-03, 3.1071e-03, -1.0642e-03, 8.3281e-05),
    7: (-4.1798, -4.9279e-02, -1.8425e-03, 2.471e-02, -1.5822e-02, 4.2806e-03, -5.4174e-04, 2.3783e-05),
    8: (-98.46, 3.5837e-02, -1.1995e-01, 1.2526e-01, -6.8626e-02, 2.0543e-02, -3.2975e-03, 2.3136e-04),
    9: (-90.208, 7.4994e-02, -1.484e-01, 1.409e-01, -6.7682e-02, 1.7171e-02, -2.308e-03, 1.3562e-04),
    10: (-26.294, 1.0424e-02, -7.5498e-02, 1.0404e-01, -6.2587e-02, 1.9785e-02, -3.4864e-03, 2.7602e-04),
    11: (90.0, 4.9873e-02, -1.7315e-01, 2.2362e-01, -1.5612e-01, 5.9353e-02, -1.1604e-02, 8.9863e-04),
    12: (-9.6394, 8.9901e-02, -1.4447e-01, 1.5129e-01, -1.0393e-01, 4.2802e-02, -9.4088e-03, 8.386e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-8")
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
