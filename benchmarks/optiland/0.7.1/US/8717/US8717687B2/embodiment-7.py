"""US8717687B2/embodiment-7: miniature camera lens, 5 elements, 2.96 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.96 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.71315, 0.463, (1.544, 55.9)),
    (5.2422, 0.246, None),
    (3.9948, 0.25, (1.64, 23.3)),
    (1.75542, 0.158, None),  # 5
    (2.4541, 0.552, (1.544, 55.9)),
    (5.0549, -0.05, None),
    (INF, 0.28, None),
    (5.5216, 0.659, (1.544, 55.9)),
    (-0.63449, 0.101, None),  # 10
    (-2.65979, 0.3, (1.544, 55.9)),
    (0.72564, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.669402, -4.30745e-02, 1.52318e-01, -5.42069e-01, 6.83685e-01, -2.10593e-01, -3.04361e-01, -4.31573e-06),
    3: (1.49374, -1.0662e-01, -2.70935e-02, 6.78139e-02, -6.67781e-01, 8.08653e-01, -4.22779e-01, 8.67278e-07),
    4: (-0.697816, -4.43798e-01, 2.39182e-01, -5.56497e-01, 4.9771e-01, -8.01276e-01, 7.42171e-01, -1.06213e-03),
    5: (-9.04691, -2.19042e-01, 2.16119e-01, -3.19471e-01, 1.17582e-01, 1.04335e-01, -8.532e-02, 2.11128e-02),
    6: (-26.7634, 7.30533e-02, -3.38943e-02, 1.04025e-02, 7.3215e-03, -6.73669e-02, 6.6412e-02, -2.59997e-02),
    7: (-19.8788, -2.23201e-01, 3.1898e-01, -4.20751e-01, 2.74685e-01, -3.68853e-02, -5.89844e-02, 2.20257e-02),
    9: (18.5416, -2.69415e-01, 3.83592e-01, -4.01329e-01, 2.20166e-01, -7.70003e-02, 6.27217e-03, 0.0),
    10: (-4.18036, -1.20586e-01, 1.68423e-01, -4.99316e-02, 4.91107e-03, -7.46078e-04, 7.79281e-05, 0.0),
    11: (-47.3117, -7.005e-02, -3.84554e-02, 2.8617e-02, -7.02604e-03, 4.85138e-03, -1.3203e-03, 0.0),
    12: (-6.92098, -9.2735e-02, 3.21837e-02, -1.03832e-02, 1.85839e-03, -1.70501e-04, 6.16966e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-7")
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
