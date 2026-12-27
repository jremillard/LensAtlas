"""US9395519B2/embodiment-3: miniature camera lens, 6 elements, 4.77 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.77 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (2.031, 0.445, (1.544, 55.9)),
    (3.077, 0.118, None),
    (3.327, 0.54, (1.544, 55.9)),
    (-9.644, 0.05, None),  # 5
    (-28.208, 0.338, (1.639, 23.5)),
    (3.88, 0.412, None),
    (10.417, 0.423, (1.639, 23.5)),
    (9.282, 0.512, None),
    (6.045, 1.143, (1.544, 55.9)),  # 10
    (-1.308, 0.114, None),
    (-4.518, 0.45, (1.544, 55.9)),
    (1.183, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.513, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.037656, -1.7569e-02, 4.3248e-04, -5.5881e-03, -8.21e-04, 0.0, 0.0, 0.0),
    3: (-4.0572, -9.2509e-02, -3.3325e-03, 1.6583e-02, 4.4011e-03, -3.0768e-03, 0.0, 0.0),
    4: (-25.726, -4.1328e-02, -1.1159e-01, 1.3464e-01, -4.2086e-02, 6.026e-04, 0.0, 0.0),
    5: (-7.6552, -1.1402e-01, 1.462e-01, -1.232e-01, 4.6031e-02, -7.6147e-03, 0.0, 0.0),
    6: (-90.0, -6.5178e-02, 1.9581e-01, -2.3639e-01, 1.0653e-01, -1.2948e-02, -8.8952e-04, 0.0),
    7: (5.514, -2.5542e-02, 9.3731e-02, -1.4563e-01, 1.0072e-01, -3.5114e-02, 5.8677e-03, 0.0),
    8: (-87.331, -1.0078e-01, 7.064e-02, -3.6773e-02, 1.6036e-02, -3.713e-03, 0.0, 0.0),
    9: (-39.939, -1.1949e-01, 7.0091e-02, -4.3615e-02, 2.1956e-02, -4.9155e-03, 3.0277e-04, 0.0),
    10: (5.8643, -2.8447e-02, 1.1764e-02, -1.0226e-02, 1.9102e-03, 5.1862e-06, -1.8662e-05, 0.0),
    11: (-8.316, 8.3327e-03, 3.3965e-02, -2.237e-02, 6.2791e-03, -9.2701e-04, 6.9961e-05, -2.1281e-06),
    12: (1.1301, -1.2301e-02, -8.1138e-04, 4.7591e-03, -1.4488e-03, 1.9505e-04, -1.2903e-05, 3.4924e-07),
    13: (-8.2477, -4.2869e-02, 1.2146e-02, -2.7789e-03, 4.1577e-04, -3.7929e-05, 1.9015e-06, -3.9757e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9395519B2/embodiment-3")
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
