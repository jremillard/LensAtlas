"""US10656383B2/embodiment-6: wide-angle lens, 6 elements, 2.95 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.95 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (-48.095, 0.349, (1.544, 55.9)),  # 1
    (-2.681, -0.01, None),
    (INF, 0.055, None),  # 3: stop
    (1.878, 0.256, (1.66, 20.4)),
    (1.348, 0.349, None),  # 5
    (9.247, 0.823, (1.544, 55.9)),
    (-2.054, 0.487, None),
    (-0.987, 0.289, (1.66, 20.4)),
    (-1.403, 0.035, None),
    (3.905, 0.782, (1.544, 55.9)),  # 10
    (-5.176, 0.234, None),
    (1.286, 0.316, (1.66, 20.4)),
    (0.768, 0.6, None),
    (INF, 0.19, (1.517, 64.2)),
    (INF, 0.077, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, 2.5908e-02, -9.3138e-02, 1.7446e-01, -2.3441e-01, 1.5256e-01, -4.1626e-02, 0.0),
    2: (-50.25, -1.7061e-01, 5.1418e-01, -1.0425e+00, 1.1612e+00, -6.899e-01, 1.6668e-01, 0.0),
    4: (-17.066, 1.1259e-01, -2.9362e-01, 4.6667e-01, -6.515e-01, 5.0136e-01, -1.8791e-01, 0.0),
    5: (-5.2507, -1.1722e-01, 2.7563e-01, -5.5868e-01, 6.1177e-01, -3.9111e-01, 1.1293e-01, 0.0),
    6: (-70.893, -5.567e-02, 1.3947e-01, -5.9581e-01, 1.2523e+00, -1.5382e+00, 9.5605e-01, -2.2538e-01),
    7: (-3.5216, -1.1111e-01, 4.9309e-02, -1.6368e-03, -1.8071e-01, 2.6712e-01, -1.6684e-01, 3.8323e-02),
    8: (-1.3755, -1.6448e-01, 9.8331e-01, -1.7267e+00, 1.6757e+00, -9.2338e-01, 2.7258e-01, -3.3935e-02),
    9: (-2.617, -1.5982e-01, 4.8723e-01, -6.0525e-01, 4.1663e-01, -1.502e-01, 2.5625e-02, -1.4907e-03),
    10: (1.9571, 1.0501e-01, -1.7465e-01, 1.0872e-01, -5.0688e-02, 1.5966e-02, -2.9844e-03, 2.4953e-04),
    11: (4.4502, 3.8399e-01, -3.4344e-01, 1.7244e-01, -5.5839e-02, 1.1245e-02, -1.2679e-03, 6.0681e-05),
    12: (-6.4935, -3.5257e-02, -1.5959e-02, -2.1992e-03, 4.5341e-03, -1.246e-03, 1.3857e-04, -5.6616e-06),
    13: (-3.7719, -5.9674e-02, 6.9785e-03, -2.2443e-04, 2.3248e-05, -4.2968e-09, -1.2619e-06, 1.0046e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656383B2/embodiment-6")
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
