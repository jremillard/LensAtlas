"""US9201216B2/embodiment-2: miniature camera lens, 6 elements, 3.63 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.63 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.148, 0.287, (1.544, 55.9)),  # 1
    (1.639, 0.34, None),
    (INF, -0.245, None),  # 3: stop
    (1.192, 0.468, (1.544, 55.9)),
    (5.425, 0.05, None),  # 5
    (4.115, 0.24, (1.65, 21.4)),
    (2.255, 0.274, None),
    (7.921, 0.319, (1.544, 55.9)),
    (-15.241, 0.46, None),
    (-3.291, 0.358, (1.65, 21.4)),  # 10
    (-5.351, 0.219, None),
    (1.687, 0.875, (1.535, 55.7)),
    (1.368, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.255, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.698, -5.473e-02, 5.1021e-02, -1.2823e-01, 1.4424e-01, -7.3729e-02, 1.5148e-02, 0.0),
    2: (-7.8065, -1.7616e-01, -1.5742e-02, 1.0233e-01, -5.5386e-03, -5.2e-02, 2.2203e-02, 0.0),
    4: (-3.525, 5.0297e-02, -3.8843e-02, -5.4938e-02, 1.3055e-01, -1.0549e-01, 7.3346e-03, 0.0),
    5: (5.0, 4.4225e-02, 1.464e-01, -7.0729e-01, 9.058e-04, 1.0475e+00, -6.0565e-01, 0.0),
    6: (5.0, -1.6348e-01, 3.1091e-01, -4.172e-01, -3.981e-01, 1.2511e+00, -6.2335e-01, 0.0),
    7: (-7.3303, -9.3348e-02, 3.0035e-01, -6.192e-01, 1.1232e+00, -1.0794e+00, 4.2552e-01, 0.0),
    8: (-9.1403, -4.9791e-02, -1.3533e-01, 3.086e-01, -4.0466e-01, 2.3961e-02, 4.8765e-01, -3.2062e-01),
    9: (-3.0046, 9.5233e-03, -2.461e-01, 4.7776e-01, -6.7492e-01, 4.9211e-01, -1.1429e-01, 0.0),
    10: (2.4239, 6.7444e-02, -2.9814e-01, 9.5903e-01, -2.499e+00, 3.362e+00, -2.3376e+00, 6.4736e-01),
    11: (5.0, -2.7326e-01, 7.2487e-01, -1.2251e+00, 1.2145e+00, -7.2531e-01, 2.3476e-01, -3.0836e-02),
    12: (-20.0, -1.277e-01, 5.5233e-02, -1.347e-02, 1.1303e-03, 3.015e-04, -8.0164e-05, 5.4761e-06),
    13: (-5.854, -6.1824e-02, 2.1945e-02, -6.2072e-03, 1.0966e-03, -1.1725e-04, 5.4524e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201216B2/embodiment-2")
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
