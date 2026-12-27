"""US11579412B2/embodiment-1: miniature camera lens, 8 elements, 8.3 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.3 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.968, None),  # 1: stop
    (2.95, 1.03, (1.545, 56.1)),
    (12.194, 0.053, None),
    (22.438, 0.33, (1.65, 21.5)),
    (7.185, 0.291, None),  # 5
    (10.58, 0.484, (1.545, 56.1)),
    (18.634, 0.165, None),
    (INF, 0.361, None),
    (182.995, 0.366, (1.669, 19.5)),
    (33.026, 0.324, None),  # 10
    (223.613, 0.527, (1.545, 56.1)),
    (-15.876, 0.894, None),
    (23.606, 0.614, (1.607, 26.6)),
    (20.508, 0.468, None),
    (5.793, 1.032, (1.566, 37.4)),  # 15
    (5.226, 0.735, None),
    (-26.103, 0.744, (1.534, 55.9)),
    (7.157, 0.257, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.542, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21614, -1.3079e-03, 1.0874e-03, -9.8956e-04, 4.5839e-04, -1.2516e-04, 1.7846e-05, -1.1158e-06, 0.0, 0.0),
    3: (-88.782, 4.0868e-03, 3.7378e-03, -4.1068e-03, 1.9725e-03, -4.4937e-04, 4.9233e-05, -2.1254e-06, 0.0, 0.0),
    4: (0.0, 1.6476e-03, 4.6173e-03, -3.2778e-03, 1.3372e-03, -2.3704e-04, 1.5098e-05, 0.0, 0.0, 0.0),
    5: (0.0, 4.2418e-03, -2.3841e-04, 2.3566e-03, -1.5178e-03, 4.8746e-04, -5.6333e-05, 0.0, 0.0, 0.0),
    6: (-46.694, -2.5224e-03, 3.1125e-03, -4.4751e-03, 5.7002e-03, -4.0715e-03, 1.7796e-03, -4.5441e-04, 6.2818e-05, -3.6381e-06),
    7: (0.0, -6.5295e-03, -2.0648e-03, 5.2499e-03, -4.6741e-03, 2.4632e-03, -7.1917e-04, 1.0738e-04, -5.9356e-06, 0.0),
    9: (0.0, -2.3947e-02, 2.3905e-05, -1.3907e-03, 1.7772e-03, -1.6648e-03, 9.3665e-04, -3.0754e-04, 5.3987e-05, -3.922e-06),
    10: (0.0, -2.3283e-02, 4.9268e-03, -9.3775e-03, 9.7459e-03, -6.0473e-03, 2.2652e-03, -5.0013e-04, 5.9697e-05, -2.9477e-06),
    11: (89.692, -8.1927e-03, -4.1975e-03, 3.5489e-03, -1.6453e-03, 4.2169e-04, -5.5015e-05, 2.239e-06, 1.8969e-07, -1.5788e-08),
    12: (0.0, -6.7696e-03, -5.1438e-03, 3.9672e-03, -1.7268e-03, 4.7396e-04, -8.1856e-05, 8.6427e-06, -5.0769e-07, 1.2613e-08),
    13: (0.0, -1.7976e-05, -4.3424e-03, 1.4155e-03, -4.3208e-04, 8.3795e-05, -9.6558e-06, 6.0159e-07, -1.5294e-08, 0.0),
    14: (0.0, -8.3767e-03, 6.974e-04, -2.1023e-04, 3.4915e-06, 4.9336e-06, -6.535e-07, 3.6133e-08, -9.4316e-10, 9.488e-12),
    15: (-0.24426, -3.2977e-02, 4.3454e-03, -7.0387e-04, 9.441e-05, -8.0999e-06, 4.3952e-07, -1.4964e-08, 2.9525e-10, -2.5815e-12),
    16: (0.0, -2.8751e-02, 3.8943e-03, -6.972e-04, 1.067e-04, -1.0733e-05, 6.6881e-07, -2.5028e-08, 5.1607e-10, -4.504e-12),
    17: (-1.0, -2.8779e-02, 4.6339e-03, -4.505e-04, 3.0085e-05, -1.3906e-06, 4.2774e-08, -8.1314e-10, 8.4153e-12, -3.5095e-14),
    18: (0.0, -2.3564e-02, 3.4148e-03, -3.1164e-04, 1.7566e-05, -6.4331e-07, 1.5865e-08, -2.7e-10, 3.0388e-12, -1.7096e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579412B2/embodiment-1")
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
