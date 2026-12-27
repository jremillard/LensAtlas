"""US12078787B2/embodiment-9: telephoto lens, 5 elements, 19.09 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 19.09 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (9.355, 0.943, (1.548, 45.8)),
    (21.151, 0.398, None),
    (8.093, 2.311, (1.544, 56)),
    (-17.692, 0.06, None),  # 5
    (16.803, 1.683, (1.639, 23.5)),
    (3.41, 1.801, None),
    (-3.553, 0.872, (1.544, 56)),
    (-3.459, 0.097, None),
    (16.442, 0.534, (1.73, 16)),  # 10
    (29.207, 9.295, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.829, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.98296, -6.9035e-04, 6.5936e-05, -5.0275e-06, 1.4895e-06, -1.424e-07, 5.469e-09),
    3: (-41.039, -6.5006e-04, -3.6184e-05, 2.2985e-05, -1.4284e-06, -2.9182e-08, 5.0085e-09),
    4: (-0.7028, 1.1136e-03, -2.1773e-04, 3.7036e-05, -3.565e-06, 9.7656e-08, 1.6992e-10),
    5: (-92.123, 1.836e-03, -5.254e-04, 7.7166e-05, -5.2844e-06, -2.3164e-08, 1.009e-08),
    6: (-50.0, -2.9241e-03, 1.1232e-04, -3.8454e-06, 6.893e-06, -9.62e-07, 3.7968e-08),
    7: (-0.8416, -9.171e-03, 1.7613e-03, -3.4776e-04, 6.1773e-05, -5.1586e-06, 1.4323e-07),
    8: (-0.14182, 9.2451e-03, -2.1888e-04, -1.266e-04, 5.3977e-05, -6.7663e-06, 2.8671e-07),
    9: (-2.5949, 1.042e-03, 1.894e-04, -1.064e-04, 3.0511e-05, -3.7284e-06, 1.5836e-07),
    10: (19.827, -9.614e-03, 1.2069e-03, -6.3863e-05, -6.9703e-06, 1.2386e-06, -4.7336e-08),
    11: (-7.0082, -1.0404e-02, 1.5608e-03, -1.5623e-04, 8.3812e-06, -6.1185e-08, -3.3248e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-9")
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
