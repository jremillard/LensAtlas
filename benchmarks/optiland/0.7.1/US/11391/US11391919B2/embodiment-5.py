"""US11391919B2/embodiment-5: telephoto lens, 6 elements, 14.42 mm, f/3.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.42 / 3.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.909, 1.321, (1.534, 55.9)),  # 1
    (25.026, 0.041, None),
    (-191.558, 0.28, (1.584, 28.2)),
    (11.041, 0.42, None),
    (21.805, 0.312, (1.584, 28.2)),  # 5
    (3.465, 0.286, None),
    (INF, 0.046, None),  # 7: stop
    (4.91, 0.89, (1.589, 61.3)),
    (-36.951, 1.271, None),
    (-5.056, 0.297, (1.566, 37.4)),  # 10
    (5.843, 0.175, None),
    (INF, -0.125, None),
    (3.842, 0.505, (1.669, 19.5)),
    (11.89, 3.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 3.749, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.38072, 1.946e-03, 4.0663e-05, -2.5562e-05, 1.8343e-05, -1.3133e-05, 3.3908e-06, -3.278e-07),
    2: (-99.0, 4.624e-03, -9.1093e-03, 9.9557e-03, -5.2448e-03, 1.4754e-03, -2.1158e-04, 1.2098e-05),
    3: (-99.0, 3.6925e-02, -3.5077e-02, 2.471e-02, -1.0383e-02, 2.5217e-03, -3.2549e-04, 1.7498e-05),
    4: (20.202, 5.5392e-02, -5.0267e-02, 2.5577e-02, -7.5692e-03, 7.3865e-04, 1.2053e-04, -2.2856e-05),
    5: (-99.0, -2.2273e-02, -1.9584e-02, 1.9916e-02, -8.9625e-03, 2.2741e-03, -2.9388e-04, 1.361e-05),
    6: (-6.5742, -5.8319e-02, 3.2647e-02, -7.5723e-03, -7.4981e-05, 8.0236e-04, -1.4972e-04, 0.0),
    8: (-16.115, -2.8719e-03, 2.666e-02, -1.6125e-02, 4.4646e-03, -4.545e-04, 0.0, 0.0),
    9: (25.564, 9.2773e-03, 6.2832e-03, -9.1545e-03, 2.9268e-03, -3.1854e-04, 0.0, 0.0),
    10: (-50.446, 1.6616e-02, -9.6572e-02, 4.5254e-02, -1.4297e-02, 3.9009e-03, -5.8378e-04, 0.0),
    11: (6.434, 5.7891e-02, -1.1906e-01, 5.9033e-02, -1.4289e-02, 1.597e-03, -3.8781e-05, 0.0),
    13: (-16.381, -6.8726e-03, 8.7438e-03, -3.6472e-04, -1.2225e-05, -2.8912e-04, 8.1709e-05, 0.0),
    14: (-99.0, -3.1141e-02, 2.0379e-02, -2.5855e-03, 3.462e-03, -3.4659e-03, 1.1784e-03, -1.3479e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391919B2/embodiment-5")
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
