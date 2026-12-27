"""US10976520B2/embodiment-1: miniature camera lens, 8 elements, 4.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.6958, 0.25, (1.64, 23.8)),  # 1
    (81.2098, 0.3, None),
    (INF, -0.2487, None),  # 3: stop
    (1.9969, 0.3582, (1.55, 56.1)),
    (1.86, 0.084, None),  # 5
    (2.167, 0.5222, (1.55, 56.1)),
    (-14.2191, 0.0516, None),
    (8.9884, 0.326, (1.67, 20.4)),
    (3.1918, 0.4455, None),
    (10.3055, 0.3688, (1.65, 23.5)),  # 10
    (9.0685, 0.2801, None),
    (5.3816, 0.4116, (1.55, 56.1)),
    (300.0, 0.2, None),
    (9.0768, 0.399, (1.65, 23.5)),
    (6.3277, 0.1, None),  # 15
    (1.4244, 0.5133, (1.55, 56.1)),
    (1.0754, 0.2794, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.6741, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-139.7326, 1.566e-02, -3.6702e-02, -3.8571e-02, 2.1345e-01, -3.2392e-01, 2.6283e-01, -1.2278e-01, 3.1132e-02, -3.3235e-03),
    2: (99.0, 7.0396e-02, -2.8436e-01, 4.947e-01, -4.3186e-01, 1.2795e-01, 1.0121e-01, -1.1297e-01, 4.2377e-02, -5.867e-03),
    4: (-15.5892, 2.4312e-01, -5.9282e-01, 9.8224e-01, -1.0859e+00, 7.4551e-01, -3.1349e-01, 7.8661e-02, -1.0822e-02, 6.2859e-04),
    5: (-16.5591, 8.6926e-02, -3.835e-01, 4.524e-01, -3.8161e-01, 3.0122e-01, -1.7635e-01, 6.2333e-02, -1.1695e-02, 8.9516e-04),
    6: (-16.7145, 3.0272e-02, -1.7981e-01, 1.163e-01, -5.6663e-02, 1.9814e-01, -2.3699e-01, 1.1775e-01, -2.6277e-02, 2.1404e-03),
    7: (85.5477, -1.1111e-01, 1.8721e-01, -3.7027e-01, 5.1764e-01, -4.5112e-01, 2.3616e-01, -7.1824e-02, 1.1683e-02, -7.8661e-04),
    8: (41.8909, -1.0251e-01, 1.949e-01, -3.9944e-01, 5.6242e-01, -5.0459e-01, 2.57e-01, -4.8304e-02, -1.0204e-02, 4.0405e-03),
    9: (-17.3934, 4.4956e-02, 1.6072e-02, -1.2292e-01, 2.7568e-01, -4.0994e-01, 4.1751e-01, -2.6248e-01, 9.097e-02, -1.3117e-02),
    10: (-99.0, -6.1389e-02, 9.5492e-02, -2.2769e-01, 3.9449e-01, -4.4044e-01, 3.0184e-01, -1.2058e-01, 2.5591e-02, -2.2241e-03),
    11: (-0.4367, -1.0607e-01, 1.0349e-01, -2.0175e-03, 2.4589e-01, -1.7386e-01, 6.5443e-02, -8.72e-03, -1.2242e-03, 3.3199e-04),
    12: (-40.3426, -1.4512e-02, 1.0552e-01, -2.405e-01, 2.4649e-01, -1.7047e-01, 8.2268e-02, -2.7086e-02, 5.4198e-03, -4.8063e-04),
    13: (99.0, -2.4107e-03, 4.3092e-02, -9.9079e-02, 6.8377e-02, -2.6074e-02, 6.3205e-03, -9.7991e-04, 8.8253e-05, -3.4694e-06),
    14: (-23.5476, 1.6185e-01, -2.9198e-01, 2.7043e-01, -2.1172e-01, 1.1418e-01, -3.8306e-02, 7.7026e-03, -8.5567e-04, 4.056e-05),
    15: (-56.2394, 9.2977e-02, -1.0846e-01, 3.073e-02, 1.4338e-03, -3.1085e-03, 9.067e-04, -1.3265e-04, 1.0085e-05, -3.1543e-07),
    16: (-6.2572, -1.9305e-01, 4.8614e-02, 2.091e-03, -2.5266e-03, 2.6756e-04, 3.7356e-05, -1.0741e-05, 8.9701e-07, -2.6301e-08),
    17: (-3.7147, -1.4238e-01, 6.5559e-02, -2.0921e-02, 4.8076e-03, -7.8694e-04, 8.7685e-05, -6.2092e-06, 2.4813e-07, -4.2104e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10976520B2/embodiment-1")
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
