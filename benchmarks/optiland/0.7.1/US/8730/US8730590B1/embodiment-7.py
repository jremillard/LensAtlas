"""US8730590B1/embodiment-7: miniature camera lens, 4 elements, 2.22 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.22 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.286, 0.835, (1.572, 58)),  # 1
    (1.919, 0.151, None),
    (INF, 0.102, None),  # 3: stop
    (-8.807, 0.43, (1.572, 58)),
    (-2.6, 0.219, None),  # 5
    (-0.987, 0.529, (1.572, 58)),
    (-0.884, 0.04, None),
    (1.015, 0.48, (1.572, 58)),
    (0.88, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.215, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.2159, 1.546e-01, 2.4853e-02, 4.3766e-02, -3.8498e-02, 6.9196e-02, 0.0, 0.0),
    2: (-1.5106, 1.6811e-01, -3.837e-01, 3.4914e+00, -1.3427e+01, 1.4932e+01, 0.0, 0.0),
    4: (0.034244, -3.3353e-01, 3.3279e-01, -5.5942e+00, 2.0147e+01, -5.1387e+01, 0.0, 0.0),
    5: (1.2634, -1.1122e-01, -1.0588e+00, 2.2756e+00, -2.8638e+00, 6.3416e-01, 0.0, 0.0),
    6: (-9.5251, -6.1581e-01, 1.6008e-02, -2.2186e+00, 7.2778e+00, -4.7939e+00, 0.0, 0.0),
    7: (-0.31427, -4.1948e-02, -2.4578e-01, 4.6557e-01, -4.7561e-01, 4.6283e-01, 0.0, 0.0),
    8: (-6.4536, 1.1674e-01, -9.4993e-01, 1.7803e+00, -1.7186e+00, 9.3187e-01, -2.7074e-01, 3.2684e-02),
    9: (-0.86283, -4.7014e-01, 9.2556e-02, 1.9004e-01, -2.1806e-01, 1.0373e-01, -2.4516e-02, 2.3282e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8730590B1/embodiment-7")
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
