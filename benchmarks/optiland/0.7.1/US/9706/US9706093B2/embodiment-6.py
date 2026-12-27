"""US9706093B2/embodiment-6: miniature camera lens, 7 elements, 3.8 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.318, None),  # 1: stop
    (1.66, 0.537, (1.544, 55.9)),
    (12.273, 0.092, None),
    (3.33, 0.245, (1.639, 23.5)),
    (1.818, 0.366, None),  # 5
    (8.541, 0.528, (1.535, 55.7)),
    (-4.055, 0.06, None),
    (-3.918, 0.23, (1.614, 25.6)),
    (-4.218, 0.175, None),
    (-1.225, 0.3, (1.614, 25.6)),  # 10
    (-1.89, 0.05, None),
    (2.097, 0.675, (1.544, 55.9)),
    (12.313, 0.58, None),
    (-3.059, 0.292, (1.535, 55.7)),
    (4.104, 0.31, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.142, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.023265, 6.3659e-03, 1.9529e-02, -2.7679e-02, 3.6299e-02, -1.349e-02, 2.9287e-03, -9.0555e-04),
    3: (10.0, -8.0057e-02, 2.1444e-01, -2.882e-01, 2.1958e-01, -4.0489e-02, -4.9456e-02, 1.4853e-02),
    4: (-25.499, -1.3467e-01, 2.8774e-01, -3.9527e-01, 3.9961e-01, -3.2083e-01, 1.7339e-01, -6.1122e-02),
    5: (-4.8861, -6.0233e-02, 1.9541e-01, -1.7958e-01, 7.5264e-02, 9.572e-02, -1.4441e-01, 5.9649e-02),
    6: (-1.0, -6.4068e-02, 4.5669e-03, -5.5809e-02, 5.2159e-02, -3.1446e-02, 1.9873e-02, 2.9564e-03),
    7: (8.8598, -5.4576e-02, -2.6424e-02, 7.0055e-03, 1.3962e-02, 4.0109e-03, -1.9337e-03, -1.5487e-03),
    8: (9.8492, -6.6158e-02, 1.9517e-02, 8.0045e-03, 3.5053e-03, 4.6121e-03, 2.2693e-03, -2.8316e-03),
    9: (5.3732, -5.7893e-02, 5.5584e-02, -1.5171e-01, 2.3797e-01, -2.3131e-01, 1.2464e-01, -2.7289e-02),
    10: (-6.3648, 1.5653e-02, 4.7473e-03, 1.1483e-03, -2.8584e-03, 1.8727e-03, 1.0961e-03, -9.6837e-04),
    11: (-0.82947, 8.4047e-02, -1.1716e-02, 1.8725e-02, -5.4917e-03, -6.6369e-04, 2.629e-04, 0.0),
    12: (-19.457, -1.7518e-02, -3.6621e-02, 1.5738e-02, 4.3524e-04, -7.1276e-03, 3.1671e-03, -3.7171e-04),
    13: (9.3259, 2.1927e-02, -6.7859e-02, 4.3398e-02, -1.7567e-02, 4.1763e-03, -5.2169e-04, 2.5522e-05),
    14: (0.52106, -3.1905e-02, -6.3825e-02, 5.6545e-02, -1.5869e-02, 1.4618e-03, 7.9648e-05, -1.5105e-05),
    15: (-7.4915, -6.6764e-02, -3.7548e-03, 1.068e-02, -4.1816e-03, 8.4984e-04, -9.3204e-05, 4.2174e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-6")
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
