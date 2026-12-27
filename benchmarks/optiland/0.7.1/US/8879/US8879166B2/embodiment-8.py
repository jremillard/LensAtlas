"""US8879166B2/embodiment-8: miniature camera lens, 6 elements, 3.9 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.9 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.646, 0.504, (1.544, 55.9)),  # 1
    (-194.035, -0.018, None),
    (INF, 0.115, None),  # 3: stop
    (-3.265, 0.24, (1.64, 23.3)),
    (-24.645, 0.118, None),  # 5
    (2.11, 0.234, (1.583, 30.2)),
    (1.877, 0.288, None),
    (14.575, 0.368, (1.544, 55.9)),
    (-13.599, 0.318, None),
    (-1.944, 0.411, (1.544, 55.9)),  # 10
    (-1.09, 0.238, None),
    (7.576, 0.706, (1.53, 55.8)),
    (1.283, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.561, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.3332, 1.118e-01, -1.3192e-01, 3.2994e-01, -6.9104e-01, 6.6606e-01, -2.7813e-01),
    2: (-1.0, -8.3187e-02, -3.6581e-03, 1.7534e-01, -5.619e-01, 7.693e-01, -4.1762e-01),
    4: (2.7158, 1.1364e-01, -8.1495e-02, 1.9353e-01, -4.475e-01, 7.1228e-01, -4.4386e-01),
    5: (-30.0, 5.467e-02, -3.2406e-02, -5.8738e-02, -1.0753e-02, 1.5063e-01, -1.7796e-01),
    6: (2.4545, -3.2646e-01, 4.2005e-02, -2.9326e-01, 3.4152e-01, -1.7634e-01, 0.0),
    7: (1.8379, -2.2102e-01, -3.0011e-02, 9.5213e-04, 5.2355e-02, -3.6132e-02, 3.2777e-03),
    8: (-13.445, -7.3879e-02, -1.3353e-02, 1.8859e-02, 1.6284e-03, 1.6956e-03, 3.1879e-04),
    9: (-5.5511, -2.5795e-02, -6.1606e-02, -8.5201e-03, 6.3402e-03, 6.2536e-03, 5.5733e-03),
    10: (-4.0971, 1.4985e-01, -4.9813e-03, -1.5785e-01, 1.3346e-01, -5.9309e-02, 1.2086e-02),
    11: (-4.0671, -2.5498e-02, 1.4583e-01, -1.0919e-01, 3.3649e-02, -4.4796e-03, 7.247e-05),
    12: (-1.0, -9.5503e-02, -1.5234e-02, 2.6629e-02, -7.7532e-03, 7.4988e-04, 8.0095e-07),
    13: (-6.339, -8.7505e-02, 2.2305e-02, -6.7871e-03, 1.4137e-03, -1.8027e-04, 1.0392e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879166B2/embodiment-8")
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
