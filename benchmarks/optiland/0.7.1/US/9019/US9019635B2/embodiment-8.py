"""US9019635B2/embodiment-8: miniature camera lens, 6 elements, 4.82 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.82 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.307, None),  # 1: stop
    (1.931, 0.857, (1.544, 55.9)),
    (-9.074, 0.1, None),
    (-24.32, 0.215, (1.634, 23.8)),
    (3.82, 0.508, None),  # 5
    (11.493, 0.385, (1.64, 23.3)),
    (-7.008, 0.182, None),
    (-1.51, 0.51, (1.633, 23.4)),
    (-3.761, 0.12, None),
    (4.555, 0.757, (1.544, 55.9)),  # 10
    (-2.165, 0.55, None),
    (-1.531, 0.446, (1.53, 55.8)),
    (17.178, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.42, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.076843, -6.377e-03, -6.4385e-03, 8.0328e-03, -2.2354e-02, 1.6882e-02, -6.0261e-03),
    3: (-30.0, -7.3492e-03, 1.5997e-02, -8.7482e-03, -3.8549e-02, 3.7636e-02, -1.1275e-02),
    4: (-30.0, -2.4665e-02, 1.2199e-01, -1.0174e-01, 1.8164e-02, 2.5198e-02, -1.0187e-02),
    5: (-12.415, -1.5345e-02, 9.0659e-02, -5.7983e-02, 2.1898e-02, -7.4282e-03, 7.0223e-03),
    6: (-1.0, -1.0041e-01, -5.4755e-02, 1.2138e-02, 8.2498e-03, -1.8062e-02, 1.4723e-02),
    7: (-1.0, 2.3594e-03, -7.4969e-02, 2.0524e-02, -5.8318e-04, -4.6315e-03, 4.4264e-03),
    8: (-2.1873, 2.1577e-01, -1.9208e-01, 1.3085e-01, -7.5841e-02, 2.7181e-02, -4.3228e-03),
    9: (1.4498, 8.2386e-02, -6.5337e-02, 4.6054e-02, -1.9975e-02, 4.6953e-03, -4.4573e-04),
    10: (-1.0, -1.0546e-01, 4.3801e-02, -1.591e-02, 3.27e-03, -1.2235e-04, -2.819e-05),
    11: (-1.7081, -7.1294e-03, 1.3456e-03, 9.7951e-03, -4.3804e-03, 7.5005e-04, -4.7924e-05),
    12: (-2.129, 1.0927e-02, 5.2881e-03, -1.048e-03, 2.8363e-05, 7.2871e-06, -5.1342e-07),
    13: (19.206, -9.9162e-03, 8.078e-04, -4.2269e-04, 7.5943e-05, -6.7057e-06, 2.3001e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019635B2/embodiment-8")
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
