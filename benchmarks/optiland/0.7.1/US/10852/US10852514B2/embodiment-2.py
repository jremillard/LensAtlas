"""US10852514B2/embodiment-2: miniature camera lens, 5 elements, 4.48 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 480.0
STOP = 1
EPD = 4.48 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.43, None),  # 1: stop
    (1.74, 0.692, (1.545, 56.1)),
    (10.612, 0.163, None),
    (-33.99, 0.216, (1.669, 19.4)),
    (6.537, 0.212, None),  # 5
    (INF, 0.211, None),
    (-134.073, 0.491, (1.566, 37.4)),
    (231.146, 0.471, None),
    (-55.149, 0.636, (1.544, 56)),
    (-2.807, 1.179, None),  # 10
    (-13.373, 0.477, (1.544, 56)),
    (2.231, 0.3, None),
    (INF, 0.12, (1.517, 64.2)),
    (INF, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.71775, 1.8386e-02, -7.0724e-03, 3.4601e-02, -5.4735e-02, 3.997e-02, -1.221e-02, 0.0, 0.0, 0.0),
    3: (31.769, -3.1524e-02, 1.477e-02, 1.3451e-02, -3.2279e-02, 1.8999e-02, -5.6219e-03, 0.0, 0.0, 0.0),
    4: (90.0, -1.7432e-02, 1.2829e-01, -9.9203e-02, 3.4163e-02, 7.0552e-03, -6.2903e-03, 0.0, 0.0, 0.0),
    5: (33.463, -2.6925e-03, 1.0433e-01, -3.647e-02, -4.3305e-02, 5.726e-02, -1.1755e-02, 0.0, 0.0, 0.0),
    7: (-99.0, -1.307e-01, 1.0634e-01, -2.7536e-01, 4.2075e-01, -3.5048e-01, 1.2345e-01, 0.0, 0.0, 0.0),
    8: (-99.0, -1.0658e-01, 1.4215e-02, -1.1186e-02, -5.0784e-03, 1.7292e-02, -1.24e-02, 3.585e-03, 0.0, 0.0),
    9: (-99.0, -4.0515e-02, 6.9621e-04, -4.5513e-02, 7.2396e-02, -7.312e-02, 4.5656e-02, -1.6041e-02, 2.927e-03, -2.1712e-04),
    10: (-13.095, -6.9723e-02, 4.3824e-02, -4.8392e-02, 4.2891e-02, -2.9229e-02, 1.3454e-02, -3.6281e-03, 5.09e-04, -2.8503e-05),
    11: (-1.6512, -1.3319e-01, 6.4546e-02, -2.3457e-02, 7.3317e-03, -1.7043e-03, 2.6661e-04, -2.6155e-05, 1.4451e-06, -3.4187e-08),
    12: (-9.5247, -5.2082e-02, 1.9048e-02, -4.8621e-03, 7.5002e-04, -5.0821e-05, -2.9302e-06, 8.1754e-07, -5.6423e-08, 1.3549e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
