"""US9651759B2/embodiment-1: miniature camera lens, 6 elements, 3.74 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 3.74 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.894, 0.5, (1.544, 55.9)),  # 1
    (-28.102, 0.215, None),
    (INF, 0.1, None),  # 3: stop
    (1.81, 0.454, (1.544, 55.9)),
    (15.834, 0.1, None),  # 5
    (2.71, 0.18, (1.661, 20.4)),
    (1.692, 0.469, None),
    (-10.025, 0.299, (1.544, 55.9)),
    (-2.276, 0.53, None),
    (-0.818, 0.365, (1.661, 20.4)),  # 10
    (-1.164, 0.077, None),
    (1.573, 0.84, (1.544, 55.9)),
    (1.332, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.206, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-26.089, -4.7564e-02, 1.6282e-02, -1.3479e-02, 1.8845e-02, -1.1845e-02, 2.5814e-03, 0.0),
    2: (20.0, -8.876e-02, 5.9244e-02, -1.5852e-02, -1.4595e-03, 0.0, 0.0, 0.0),
    4: (-2.2719, -2.5441e-02, -3.6007e-02, 5.5618e-02, -1.281e-01, 0.0, 0.0, 0.0),
    5: (-90.0, -1.3138e-01, 5.0092e-02, -5.8401e-02, -8.1382e-02, 5.774e-02, -3.6405e-02, 0.0),
    6: (-18.248, -8.0694e-02, 1.6444e-01, -8.4675e-03, -1.2712e-01, 5.2761e-02, 7.8168e-03, 0.0),
    7: (-7.4714, 4.9091e-02, 3.8043e-02, 1.3262e-01, -1.9692e-01, 1.0232e-01, -2.2683e-02, 0.0),
    8: (-13.881, -9.4579e-02, -2.746e-02, 1.1715e-02, 1.6826e-03, 1.2973e-02, 6.466e-02, -3.8785e-02),
    9: (2.4031, 7.7355e-04, -1.7016e-02, 3.1364e-02, 3.5511e-02, -3.753e-03, 5.903e-05, 0.0),
    10: (-3.8686, -6.0686e-02, -2.6676e-02, 1.1676e-01, -4.654e-02, -6.6649e-03, 3.2906e-03, 5.3306e-04),
    11: (-0.70553, 1.187e-01, -5.4613e-02, 2.1434e-02, 1.0691e-02, -2.8427e-03, -2.6029e-03, 7.3541e-04),
    12: (-10.82, -1.4046e-01, 7.0224e-02, -4.4092e-02, 2.1161e-02, -5.7903e-03, 8.4021e-04, -5.2173e-05),
    13: (-5.5683, -5.9708e-02, 2.3245e-02, -8.7783e-03, 2.2755e-03, -3.8192e-04, 3.623e-05, -1.4472e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651759B2/embodiment-1")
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
