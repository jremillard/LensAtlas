"""US8649113B1/table-15: miniature camera lens, 5 elements, 1.82 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.82 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.425, 0.22, (1.64, 23.3)),  # 1
    (3.111, 0.108, None),
    (INF, -0.058, None),  # 3: stop
    (1.273, 0.425, (1.544, 55.9)),
    (-3.915, 0.27, None),  # 5
    (-1.427, 0.22, (1.64, 23.3)),
    (INF, 0.06, None),
    (-2.654, 0.562, (1.544, 55.9)),
    (-0.558, 0.03, None),
    (1.155, 0.376, (1.535, 56.3)),  # 10
    (0.469, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.2415, -3.8794e-02, 3.4248e-01, -1.5333e+00, 4.5717e+00, -3.8141e+00, 0.0, 0.0),
    2: (-3.7352, 9.1554e-02, -4.2385e-01, 9.7067e+00, -4.3669e+01, 9.9756e+01, 0.0, 0.0),
    4: (-2.2117, 1.4911e-01, -3.2616e-01, 1.5391e+00, -1.4863e+00, 0.0, 0.0, 0.0),
    5: (-24.921, -7.0087e-01, 4.0807e-01, -6.434e+00, 1.3714e+01, 0.0, 0.0, 0.0),
    6: (-7.9075, -2.1212e+00, 2.1723e+00, -1.9919e+01, 9.5386e+01, -1.1524e+02, 0.0, 0.0),
    7: (3.0, -8.5466e-01, 1.0275e+00, -2.2851e-01, 0.0, 0.0, 0.0, 0.0),
    8: (11.479, 3.6193e-01, -1.7654e+00, 7.6836e+00, -2.092e+01, 3.7651e+01, -3.8675e+01, 1.6961e+01),
    9: (-2.0581, -3.1121e-01, -9.0946e-02, 1.3648e+00, -1.9941e+00, 8.1631e-01, 3.7906e+00, -3.8064e+00),
    10: (-3.4524, -9.5149e-01, 1.5959e+00, -1.8369e+00, 1.496e+00, -7.8164e-01, 2.3266e-01, -3.0162e-02),
    11: (-3.268, -5.5387e-01, 9.0404e-01, -1.0319e+00, 7.6333e-01, -3.4968e-01, 8.91e-02, -9.5781e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-15")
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
