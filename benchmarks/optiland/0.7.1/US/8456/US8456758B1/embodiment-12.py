"""US8456758B1/embodiment-12: miniature camera lens, 5 elements, 3.6 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.6 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.216, None),  # 1: stop
    (1.38164, 0.622, (1.544, 55.9)),
    (48.321, 0.05, None),
    (-29.6259, 0.256, (1.64, 23.3)),
    (4.3586, 0.287, None),  # 5
    (15.1492, 0.46, (1.544, 55.9)),
    (25.068379, 0.372, None),
    (-6.413913, 0.423, (1.64, 23.3)),
    (-74.174358, 0.067, None),
    (1.13097, 0.554, (1.544, 55.9)),  # 10
    (1.01517, 0.4, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0457191, -2.7327e-02, 6.1314e-02, -2.27988e-01, 1.8351e-01, -5.72448e-02, -1.19416e-01, 0.0),
    3: (14.3813, -1.71801e-01, 3.66961e-01, -7.80921e-01, 9.71179e-02, 9.51082e-01, -6.50402e-01, 0.0),
    4: (-90.0, -9.81409e-02, 4.91272e-01, -6.85393e-01, -3.97424e-01, 1.79177e+00, -1.0168e+00, 0.0),
    5: (-90.0, 1.51742e-01, 1.36636e-01, -4.23011e-01, 1.18673e+00, -1.6401e+00, 1.02522e+00, 0.0),
    6: (-90.0, -1.05247e-01, -2.68237e-01, 9.43777e-01, -1.14921e+00, -2.95778e-01, 1.91278e+00, -1.26653e+00),
    7: (-1.0, 5.21903e-03, -4.72844e-01, 9.15058e-01, -1.00865e+00, 6.25198e-01, -1.52262e-01, 0.0),
    8: (-90.0, 4.78064e-01, -1.29575e+00, 2.16446e+00, -2.83695e+00, 2.44299e+00, -1.22102e+00, 2.59071e-01),
    9: (-90.0, 3.09993e-02, 7.1543e-02, -2.98438e-01, 3.10013e-01, -1.66026e-01, 4.53898e-02, -4.91693e-03),
    10: (-7.20482, -3.47473e-01, 1.25152e-01, -1.71724e-03, -9.45138e-03, 2.74136e-03, -3.42708e-04, 1.69097e-05),
    11: (-4.4376, -2.29779e-01, 1.2852e-01, -5.67958e-02, 1.64591e-02, -2.64114e-03, 1.73636e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-12")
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
