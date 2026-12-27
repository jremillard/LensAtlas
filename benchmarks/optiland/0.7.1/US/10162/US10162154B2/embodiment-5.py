"""US10162154B2/embodiment-5: miniature camera lens, 5 elements, 3.608 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.608 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.189665719, 0.477, (1.515, 56.55)),
    (8.918315222, 0.0, None),
    (INF, 0.246, None),
    (7.003056074, 0.2, (1.642, 22.46)),  # 5
    (2.920851274, 0.138, None),
    (4.653985604, 0.362, (1.545, 55.96)),
    (98.53659565, 0.552, None),
    (-2.838031344, 0.574, (1.545, 55.96)),
    (-0.908515551, 0.101, None),  # 10
    (2.741923742, 0.5, (1.545, 55.96)),
    (0.832282462, 0.699, None),
    (INF, 0.42, (1.517, 64.13)),
    (INF, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-10.50716, 8.913278e-02, 2.168711e-02, -5.284028e-01, 1.385517e+00, -2.021124e+00, 1.545112e+00, -5.04611e-01, 5.170214e-05),
    3: (52.33785, -1.339765e-01, 2.499367e-01, -1.026952e+00, 1.862987e+00, -1.9595e+00, 1.12289e+00, -2.816156e-01, 0.0),
    5: (-89.99769, -1.830976e-01, 1.887057e-01, -7.193344e-01, 1.223219e+00, -1.030845e+00, 4.595176e-01, -9.021415e-02, 0.0),
    6: (-41.6556, -9.999981e-02, 3.429158e-01, -9.476619e-01, 1.347754e+00, -1.01941e+00, 3.919304e-01, -6.233154e-02, 0.0),
    7: (-13.87658, -2.55807e-01, 6.421288e-01, -1.009673e+00, 9.80879e-01, -6.022611e-01, 2.265596e-01, -3.940238e-02, 0.0),
    8: (-90.0, -2.214762e-01, 3.794872e-01, -6.740963e-01, 9.184728e-01, -8.126355e-01, 3.962298e-01, -7.666665e-02, 0.0),
    9: (1.755347, -1.850487e-01, 2.301196e-01, -3.839387e-01, 4.833072e-01, -3.371262e-01, 1.256189e-01, -1.960607e-02, 0.0),
    10: (-2.005226, -3.81831e-02, 1.97543e-02, -8.668957e-02, 9.047108e-02, -2.511224e-02, -7.460095e-04, 7.758527e-04, 0.0),
    11: (-89.99959, 2.886319e-02, -5.073381e-02, 2.831889e-02, -9.613444e-03, 1.857748e-03, -1.838385e-04, 7.241752e-06, 0.0),
    12: (-5.161434, -3.911445e-02, 9.902588e-03, -2.225475e-03, 2.934581e-04, -2.732525e-05, 1.900364e-06, -7.543135e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162154B2/embodiment-5")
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
