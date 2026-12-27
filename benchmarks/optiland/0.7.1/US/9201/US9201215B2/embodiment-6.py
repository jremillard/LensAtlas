"""US9201215B2/embodiment-6: miniature camera lens, 5 elements, 3.4 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.4 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.259, None),  # 1: stop
    (1.346, 0.564, (1.565, 57.5)),
    (17.353, 0.045, None),
    (-7.183, 0.21, (1.64, 23.3)),
    (14.366, 0.393, None),  # 5
    (-8.69, 0.356, (1.565, 57.5)),
    (-11.392, 0.271, None),
    (-2.557, 0.328, (1.64, 23.3)),
    (-3.533, 0.059, None),
    (1.675, 0.918, (1.565, 57.5)),  # 10
    (1.492, 0.467, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18314, -3.6905e-02, 2.0194e-01, -9.7098e-01, 2.0238e+00, -2.156e+00, 7.7437e-01, 0.0),
    3: (-0.062722, -6.2284e-02, -6.4972e-01, 3.0537e+00, -6.3663e+00, 6.2276e+00, -2.3691e+00, 0.0),
    4: (-19.792, -3.0258e-03, -2.1119e-01, 2.0368e+00, -4.8514e+00, 5.2506e+00, -2.0473e+00, 0.0),
    5: (3.0, 9.1349e-02, 1.8595e-01, -2.0511e-01, 6.5971e-01, -1.2284e+00, 1.0017e+00, 0.0),
    6: (-14.853, -1.4691e-01, -2.2656e-01, -1.988e+00, 1.2685e+01, -3.0723e+01, 3.4724e+01, -1.5092e+01),
    7: (-2.6157, 1.4746e-01, -1.0445e+00, 8.643e-01, 1.2899e+00, -3.6649e+00, 3.2998e+00, -1.0216e+00),
    8: (-5.3142, 9.2923e-01, -1.8638e+00, 1.868e+00, -1.246e+00, 5.2024e-01, -1.2923e-01, 1.8359e-02),
    9: (1.5868, 5.0376e-01, -6.676e-01, 3.4999e-01, -3.951e-02, -4.0951e-02, 1.8617e-02, -2.4751e-03),
    10: (-1.4261, -3.5512e-01, 1.1174e-01, 1.0129e-02, -1.2626e-02, 2.2287e-03, 3.094e-05, -3.1623e-05),
    11: (-3.9026, -1.7581e-01, 1.0892e-01, -6.216e-02, 2.4814e-02, -6.1618e-03, 8.2935e-04, -4.544e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201215B2/embodiment-6")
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
