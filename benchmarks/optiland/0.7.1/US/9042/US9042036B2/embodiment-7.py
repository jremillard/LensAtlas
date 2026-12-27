"""US9042036B2/embodiment-7: miniature camera lens, 7 elements, 5.15 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.15 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.214, None),  # 1: stop
    (2.57008, 0.26, (1.64, 23.3)),
    (1.98678, 0.109, None),
    (2.16112, 0.99, (1.535, 56.3)),
    (-11.9236, 0.379, None),  # 5
    (-4.4597, 0.372, (1.64, 23.3)),
    (-351.8649, 0.32, None),
    (6.3434, 0.581, (1.544, 55.9)),
    (-12.2842, 0.349, None),
    (-1.87247, 0.32, (1.64, 23.3)),  # 10
    (-2.19775, 0.05, None),
    (-96.5726, 0.534, (1.535, 56.3)),
    (-2.06768, 0.301, None),
    (-14.9306, 0.829, (1.535, 56.3)),
    (1.63016, 0.8, None),  # 15
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.475, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.98315, 6.28108e-03, 8.34375e-03, -5.61055e-03, 2.84857e-04, 2.80938e-04, 0.0),
    3: (-7.441, 4.042e-03, 8.02567e-03, -6.71462e-03, 2.22911e-03, -3.6543e-04, 0.0),
    4: (-4.79409, -1.98815e-02, 3.10872e-02, -3.05136e-02, 1.12996e-02, 4.04056e-04, -1.51237e-03),
    5: (-1.0, -3.62901e-02, -7.613e-03, 6.61852e-03, -1.00451e-02, 5.85395e-03, -1.38569e-03),
    6: (-10.5906, -8.42035e-02, 4.54276e-02, -3.0307e-02, 1.68226e-02, -5.15313e-03, 7.32908e-04),
    7: (5.0, -6.05532e-02, 3.34852e-02, -1.34686e-02, 3.88702e-03, -9.82442e-04, 1.59137e-04),
    8: (-1.0, -3.31666e-02, -9.51171e-03, 3.31767e-03, -1.20824e-03, -3.10412e-04, 1.45176e-04),
    9: (-20.0, 7.05646e-03, -2.15858e-02, 3.33997e-03, 1.47744e-04, 1.46196e-05, -2.35752e-05),
    10: (-1.81336, 1.08256e-01, -8.36367e-02, 4.26491e-02, -1.53846e-02, 3.5182e-03, -3.75537e-04),
    11: (-2.64084, 3.64798e-02, -2.74059e-02, 1.25566e-02, -3.97264e-03, 7.99145e-04, -6.73076e-05),
    12: (-1.0, -3.54952e-02, 1.3591e-02, -3.01045e-03, 3.53923e-04, -2.68548e-06, -3.0057e-06),
    13: (-7.56703, -7.56976e-03, 1.70535e-04, 3.99191e-03, -1.30996e-03, 1.6413e-04, -7.49706e-06),
    14: (4.58213, -3.08613e-02, 2.61409e-03, 3.19026e-05, 3.18273e-05, 5.26362e-07, -4.9072e-07),
    15: (-6.57759, -1.97875e-02, 2.87199e-03, -3.63595e-04, 2.74548e-05, -1.28243e-06, 2.72669e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9042036B2/embodiment-7")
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
