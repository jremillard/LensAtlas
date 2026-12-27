"""US10852514B2/embodiment-3: miniature camera lens, 5 elements, 3.79 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 3.79 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.373, None),  # 1: stop
    (1.308, 0.579, (1.545, 56.1)),
    (5.582, 0.116, None),
    (-13.996, 0.208, (1.669, 19.4)),
    (7.016, 0.142, None),  # 5
    (INF, 0.157, None),
    (239.814, 0.385, (1.566, 37.4)),
    (-11.293, 0.527, None),
    (7.076, 0.319, (1.544, 56)),
    (-8.415, 0.913, None),  # 10
    (-1.303, 0.352, (1.534, 55.9)),
    (-28.6, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.133, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.73763, 5.4928e-02, -6.4897e-02, 3.1493e-01, -5.9475e-01, 5.9482e-01, -2.4995e-01, 0.0, 0.0, 0.0),
    3: (26.262, -1.2662e-01, 1.0901e-01, -4.6662e-02, -1.0554e-01, 2.0253e-01, -1.477e-01, 0.0, 0.0, 0.0),
    4: (-97.707, -1.4783e-01, 4.3821e-01, -1.9805e-01, -4.9956e-01, 8.8803e-01, -4.2924e-01, 0.0, 0.0, 0.0),
    5: (49.939, -9.5719e-02, 6.2328e-01, -1.0524e+00, 1.6995e+00, -1.9012e+00, 1.1353e+00, 0.0, 0.0, 0.0),
    7: (0.0, -2.7312e-01, 3.1713e-01, -9.8211e-01, 1.8927e+00, -2.3871e+00, 1.2744e+00, 0.0, 0.0, 0.0),
    8: (20.0, -2.2758e-01, 6.3194e-02, 7.3766e-02, -6.2858e-01, 1.2354e+00, -1.1718e+00, 4.5376e-01, 0.0, 0.0),
    9: (0.0, -1.1754e-01, -1.8443e-01, 4.8133e-01, -1.0805e+00, 1.5054e+00, -1.3263e+00, 7.034e-01, -2.0095e-01, 2.3725e-02),
    10: (-96.387, -5.8974e-02, -9.7472e-02, 1.5515e-01, -1.9813e-01, 1.7175e-01, -8.313e-02, 2.1673e-02, -2.8077e-03, 1.3454e-04),
    11: (-1.0151, -4.3418e-02, -3.0267e-02, 1.096e-01, -7.8259e-02, 2.9364e-02, -6.5894e-03, 8.8787e-04, -6.6313e-05, 2.1103e-06),
    12: (89.368, -5.2229e-02, -2.8698e-02, 5.5494e-02, -3.5022e-02, 1.2298e-02, -2.6578e-03, 3.5069e-04, -2.5734e-05, 7.9904e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-3")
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
