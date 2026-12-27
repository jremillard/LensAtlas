"""US10782505B2/embodiment-2: miniature camera lens, 6 elements, 6.55 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.55 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.789, 0.672, (1.545, 56)),  # 1
    (10.48, 0.205, None),
    (INF, -0.091, None),  # 3: stop
    (7.707, 0.296, (1.545, 56)),
    (31.073, 0.037, None),  # 5
    (5.915, 0.218, (1.669, 19.5)),
    (2.588, 1.394, None),
    (-24.84, 0.237, (1.544, 56)),
    (8.803, 0.751, None),
    (-5.259, 0.633, (1.639, 23.2)),  # 10
    (-2.154, 0.04, None),
    (-2.276, 0.284, (1.544, 56)),
    (41.336, 0.284, None),
    (INF, 0.104, (1.517, 64.2)),
    (INF, 0.757, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.3759, 6.3586e-03, -5.237e-03, 7.3474e-03, -4.3648e-03, 7.9774e-04, 0.0, 0.0),
    2: (-5.7703, -4.5684e-04, -4.6376e-04, -1.1908e-04, 1.284e-04, 1.3641e-04, 0.0, 0.0),
    4: (3.7692, 1.2632e-04, 1.1715e-04, -1.4386e-04, -3.2197e-04, -2.9461e-04, 0.0, 0.0),
    5: (90.0, -1.8577e-01, 5.1008e-01, -6.5874e-01, 4.6001e-01, -1.7305e-01, 2.7423e-02, 0.0),
    6: (-61.72, -1.894e-01, 6.0594e-01, -8.1854e-01, 6.2351e-01, -2.5961e-01, 4.6611e-02, 0.0),
    7: (-35.453, 1.7341e-01, -1.5408e-01, 2.231e-01, -1.7087e-01, 6.0324e-02, 0.0, 0.0),
    8: (2.6611, -2.9814e-03, -6.528e-02, 2.5433e-01, -3.0953e-01, 1.6581e-01, -3.6991e-02, 0.0),
    9: (30.245, 1.4709e-02, -5.6375e-02, 2.1187e-01, -1.9289e-01, 7.5884e-02, -1.2237e-02, 0.0),
    10: (13.078, -3.5722e-02, -4.0305e-02, -8.7259e-02, 1.4148e-01, -8.2515e-02, 1.8596e-02, 0.0),
    11: (0.58196, 1.4196e-02, -7.3757e-02, 3.8755e-02, -1.7804e-04, -9.287e-03, 2.8627e-03, 0.0),
    12: (-8.0952, -2.0545e-01, 2.0829e-01, -8.722e-02, -1.0173e-02, 1.9617e-02, -5.4955e-03, 4.9248e-04),
    13: (-26.636, -1.775e-01, 2.1105e-01, -1.4769e-01, 5.7728e-02, -1.3096e-02, 1.577e-03, -7.6817e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-2")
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
