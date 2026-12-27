"""US8922914B2/embodiment-5: miniature camera lens, 4 elements, 2 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.041, None),  # 1: stop
    (1.565, 0.477, (1.544, 55.9)),
    (-3.18, 0.17, None),
    (-7.308, 0.28, (1.634, 23.8)),
    (3.648, 0.142, None),  # 5
    (-1.291, 0.542, (1.544, 55.9)),
    (-0.408, 0.05, None),
    (-50.0, 0.372, (1.544, 55.9)),
    (0.54, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.76502, -1.1794e-01, -7.5448e-01, 1.9908e+00, -9.2872e+00, 6.3709e-01, -4.1868e-01, 0.0),
    3: (-9.833, -7.2144e-01, -2.4271e-01, -5.6462e-01, 2.8312e+00, -1.8205e+00, -7.199e+00, 0.0),
    4: (-0.29563, -1.009e+00, -1.1457e+00, -1.5911e+00, 2.4782e+01, -2.5373e+01, 0.0, 0.0),
    5: (-1.0, -3.4592e-01, 8.34e-01, -2.3188e+00, -2.8805e+00, 9.2674e+00, 0.0, 0.0),
    6: (0.1751, 1.2847e-01, 5.1117e-01, 1.9915e+01, -1.1262e+02, 2.4908e+02, -2.4838e+02, 9.3011e+01),
    7: (-3.0798, -9.6377e-01, 2.677e+00, -3.5915e+00, 2.1394e+00, 9.003e+00, -1.4722e+01, 5.4937e+00),
    8: (-1.0, 2.0736e-01, -6.9578e-01, 8.5847e-01, -5.8299e-01, -4.0628e-02, 3.5286e-01, -1.4678e-01),
    9: (-7.4198, -2.6022e-01, 4.1459e-01, -6.4646e-01, 6.1971e-01, -3.6705e-01, 1.1884e-01, -1.565e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922914B2/embodiment-5")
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
