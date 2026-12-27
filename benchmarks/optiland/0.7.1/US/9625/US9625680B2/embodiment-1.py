"""US9625680B2/embodiment-1: miniature camera lens, 5 elements, 3.19 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.19 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (2.97, 0.504, (1.544, 55.9)),
    (-11.537, 0.109, None),
    (6.189, 0.513, (1.544, 55.9)),
    (-2.334, 0.143, None),  # 5
    (-0.995, 0.24, (1.639, 23.5)),
    (-2.22, 0.445, None),
    (-2.006, 0.389, (1.639, 23.5)),
    (-2.53, 0.05, None),
    (1.277, 0.892, (1.639, 23.5)),  # 10
    (1.188, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-47.907, 1.0783e-01, -4.364e-01, 3.2888e-01, -2.5545e-01, -2.8005e-02, -7.8813e-02),
    3: (-1.0, -3.0762e-01, -5.0589e-02, 1.5386e-01, -1.648e-01, 1.7647e-01, -2.0106e-01),
    4: (-23.452, -1.8478e-01, -1.9062e-01, 6.0069e-01, -7.7492e-01, 7.6303e-01, -4.0751e-01),
    5: (-1.0, 6.085e-02, -4.2386e-01, 4.6846e-01, -3.6023e-01, 2.9848e-01, -1.2565e-01),
    6: (-6.8502, -1.0885e-01, -1.4262e-03, -1.6698e-01, 3.8505e-01, -1.5691e-01, 0.0),
    7: (-50.0, 9.1871e-02, -1.497e-01, 1.0552e-01, -5.2244e-02, 1.611e-02, 0.0),
    8: (-61.899, 1.5025e-02, -1.0523e-01, -1.0573e-01, 2.2074e-01, -1.5772e-01, 3.7084e-02),
    9: (1.1216, -1.9372e-01, 2.0764e-01, -1.8852e-01, 7.5487e-02, 1.1125e-02, -7.2728e-03),
    10: (-13.166, -1.7433e-01, -8.4122e-02, 1.6115e-01, -8.3709e-02, 2.041e-02, -2.2683e-03),
    11: (-3.879, -1.2789e-01, 5.7388e-02, -1.8579e-02, 3.7099e-03, -4.1697e-04, 1.8835e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-1")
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
