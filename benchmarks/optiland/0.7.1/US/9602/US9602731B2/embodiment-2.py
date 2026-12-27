"""US9602731B2/embodiment-2: wide-angle lens, 6 elements, 2 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.555, 0.531, (1.544, 55.9)),  # 1
    (1.389, 1.442, None),
    (-6.708, 1.465, (1.583, 30.2)),
    (-2.86, 0.119, None),
    (-3.594, 0.5, (1.514, 56.8)),  # 5
    (-5.885, -0.016, None),
    (INF, 0.311, None),  # 7: stop
    (1.617, 1.448, (1.544, 55.9)),
    (-1.344, 0.117, None),
    (-1.013, 0.5, (1.633, 23.4)),  # 10
    (-8.071, 0.388, None),
    (1.863, 0.742, (1.53, 55.8)),
    (2.37, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.644, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.77577, -1.3883e-02, 2.0332e-03, -1.348e-04, 4.1148e-06, 0.0, 0.0),
    2: (-0.86801, -1.6178e-03, 2.5925e-03, -1.6205e-03, 9.0545e-04, 0.0, 0.0),
    3: (16.471, -2.4691e-02, 7.2677e-04, 4.6834e-03, -2.1671e-03, 0.0, 0.0),
    4: (-19.829, 4.0184e-02, 2.0455e-02, -6.9494e-02, 4.3068e-02, 6.5808e-04, 0.0),
    5: (9.7295, 1.6805e-01, -1.3407e-01, 3.7576e-04, -1.0017e-02, -1.0367e-02, 0.0),
    6: (31.884, -2.0056e-01, 1.8606e-01, -2.0516e-01, 9.987e-02, 0.0, 0.0),
    8: (-6.2878, -9.5333e-03, -5.07e-03, -1.6515e-02, 4.2845e-03, 1.456e-02, -5.0075e-05),
    9: (-0.41998, 8.8047e-02, -1.2879e-01, 1.3813e-01, -7.1978e-02, 1.4989e-02, 0.0),
    10: (-3.1155, 6.0043e-02, -1.3176e-01, 1.3817e-01, -7.168e-02, 0.0, 0.0),
    11: (-87.056, 1.1899e-01, -1.5316e-02, -7.8675e-03, 2.0965e-03, 1.3767e-04, 0.0),
    12: (-6.654, -2.8162e-02, 1.0667e-02, -2.463e-03, 3.3846e-04, -1.938e-05, -4.4909e-07),
    13: (-0.6724, -7.1865e-02, 1.5406e-02, -2.7094e-03, 2.728e-04, -8.1268e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9602731B2/embodiment-2")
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
