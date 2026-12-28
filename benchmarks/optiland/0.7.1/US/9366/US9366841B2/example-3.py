"""US9366841B2/example-3: miniature camera lens, 6 elements, 4.4 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.4 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.116, 0.551, (1.535, 56.1)),  # 1
    (-7.599, -0.025, None),
    (INF, 0.16, None),  # 3: stop
    (2.39, 0.354, (1.6355, 24)),
    (1.004, 0.156, None),  # 5
    (1.789, 0.619, (1.535, 56.1)),
    (-8.278, 0.551, None),
    (-1.271, 0.402, (1.6142, 26)),
    (-1.843, 0.023, None),
    (3.656, 0.492, (1.535, 56.1)),  # 10
    (-1.991, 0.161, None),
    (-3.502, 0.349, (1.535, 56.1)),
    (1.956, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 1.107, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.1565, -6.19e-03, 1.204e-02, -3.11e-02, 1.757e-02, 1.462e-03, -4.37e-03, 0.0),
    2: (-393.3, 3.189e-02, -1.1e-02, 2.523e-02, -5.143e-02, 1.388e-02, 4.468e-03, 0.0),
    4: (-14.07, 1.397e-02, -1.095e-02, 5.538e-02, -7.193e-02, 2.032e-03, 3.502e-03, -2.582e-03),
    5: (-5.132, 3.611e-02, -1.233e-02, -1.242e-02, -2.266e-03, -6.22e-04, -6.606e-03, -1.153e-02),
    6: (-7.612, 1.627e-02, 1.227e-02, -6.782e-03, 3.4e-02, -1.66e-02, -1.613e-03, -2.404e-03),
    7: (-19.88, -1.612e-02, 1.547e-02, -7.175e-02, 5.162e-02, -6.116e-03, -1.47e-03, 2.681e-04),
    8: (0.3845, 2.391e-01, -1.544e-01, 1.264e-01, -2.749e-02, -5.408e-03, -5.93e-03, 0.0),
    9: (-0.4583, -4.857e-02, 4.264e-02, 2.085e-03, -4.194e-03, -5.846e-03, 0.0, 0.0),
    10: (-7.81, -1.355e-01, 3.89e-02, -1.125e-02, -1.195e-03, -1.604e-03, 0.0, 0.0),
    11: (-24.85, 3.149e-02, -1.625e-02, -2.313e-03, 4.426e-04, 1.64e-04, 0.0, 0.0),
    12: (-3.227, 1.364e-03, 3.79e-03, 8.474e-05, -3.919e-05, -3.888e-05, 1.597e-06, 1.48e-06),
    13: (-20.78, -4.456e-02, 6.05e-03, -6.68e-04, 1.251e-05, 8.848e-06, 9.305e-07, -2.851e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366841B2/example-3")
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
