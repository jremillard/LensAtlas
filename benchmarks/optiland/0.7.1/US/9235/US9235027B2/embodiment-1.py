"""US9235027B2/embodiment-1: miniature camera lens, 6 elements, 3.8 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.308, None),  # 1: stop
    (1.544, 0.521, (1.56, 57)),
    (6.768, 0.086, None),
    (2.655, 0.231, (1.639, 23.5)),
    (1.607, 0.35, None),  # 5
    (-100.0, 0.651, (1.56, 57)),
    (-2.722, 0.274, None),
    (-0.844, 0.334, (1.639, 23.5)),
    (-1.219, 0.04, None),
    (1.607, 0.456, (1.56, 57)),  # 10
    (3.767, 0.566, None),
    (-2.984, 0.3, (1.535, 55.7)),
    (8.854, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.418, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.021401, 6.8318e-03, 2.8743e-02, -4.513e-02, 5.9783e-02, -1.4434e-02, 8.8853e-03, -2.0347e-02),
    3: (6.9538, -1.2529e-01, 3.0413e-01, -3.8453e-01, 2.5598e-01, -6.7606e-02, -1.8534e-02, -3.2119e-02),
    4: (-30.0, -9.8015e-02, 1.9953e-01, -1.7897e-01, 2.7044e-02, -3.1241e-02, 1.1327e-02, -3.2528e-02),
    5: (-4.5836, -4.6191e-02, 2.1559e-01, -1.3114e-01, 5.2874e-03, 2.3484e-02, 8.1069e-03, 1.1692e-02),
    6: (-1.0, -8.5616e-02, 2.2194e-02, -9.7451e-02, 9.234e-02, -1.898e-02, 5.1793e-02, -1.5479e-02),
    7: (3.5871, -4.187e-02, 8.1512e-02, -2.0117e-01, 3.2118e-01, -3.1994e-01, 1.9621e-01, -4.7365e-02),
    8: (-3.3648, -7.7136e-03, 3.3032e-02, 1.3678e-02, -4.9487e-03, 2.3828e-04, -6.5211e-04, -3.3352e-04),
    9: (-0.96881, 9.5925e-02, -1.4022e-02, 2.4878e-02, -6.3796e-03, -5.5688e-04, 6.746e-05, 0.0),
    10: (-12.088, 4.3129e-02, -1.7447e-01, 1.5175e-01, -8.1992e-02, 2.4872e-02, -3.7222e-03, 2.1334e-04),
    11: (-5.8362, 3.4506e-02, -1.4347e-01, 1.0829e-01, -4.6927e-02, 1.2456e-02, -1.8681e-03, 1.1825e-04),
    12: (0.36605, -8.568e-03, -7.9235e-02, 7.6894e-02, -2.8218e-02, 5.2193e-03, -4.7983e-04, 1.7237e-05),
    13: (-1.0, -8.3979e-02, -1.3747e-02, 3.173e-02, -1.4845e-02, 3.2608e-03, -3.4239e-04, 1.3814e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-1")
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
