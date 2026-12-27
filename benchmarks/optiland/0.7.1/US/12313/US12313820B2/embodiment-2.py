"""US12313820B2/embodiment-2: wide-angle lens, 6 elements, 2.13 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.13 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.837, None),  # 1: stop
    (-24.179, 0.309, (1.5352, 56.09)),
    (3.149, 0.982, None),
    (2.331, 0.325, (1.6049, 27.6)),
    (3.998, 0.271, None),  # 5
    (6.268, 0.518, (1.5352, 56.09)),
    (-2.205, 0.285, None),
    (-46.24, 0.28, (1.6713, 19.24)),
    (4.525, 0.112, None),
    (-22.339, 1.146, (1.5352, 56.09)),  # 10
    (-0.81, 0.397, None),
    (5.639, 0.28, (1.5983, 28.1)),
    (0.863, 0.445, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 1.8354e-01, -1.335e-01, 8.3515e-02, -3.8824e-02, 1.2792e-02, -2.8824e-03, 4.2248e-04, -3.6252e-05, 1.3728e-06),
    3: (0.0, 2.1501e-01, -1.0678e-01, -2.8054e-02, 1.3749e-01, -1.4938e-01, 8.0803e-02, -2.3837e-02, 3.6878e-03, -2.3548e-04),
    4: (0.0, -1.0677e-01, -6.6991e-02, -3.0152e-01, 7.6587e-01, -6.6361e-01, 2.3279e-01, 3.5015e-01, -6.2528e-01, 2.8195e-01),
    5: (0.0, -3.759e-02, -1.6113e-01, 2.5995e-01, -1.0876e+00, 1.7062e+01, -8.7016e+01, 2.2292e+02, -2.8754e+02, 1.4913e+02),
    6: (0.0, -1.0831e-02, -6.1853e-01, 1.2e+01, -1.4168e+02, 9.998e+02, -4.3442e+03, 1.1345e+04, -1.6327e+04, 9.9389e+03),
    7: (0.0, -2.1291e-01, -2.1931e-01, 2.5107e+00, -2.0923e+01, 9.9637e+01, -2.9201e+02, 5.1438e+02, -5.0061e+02, 2.0601e+02),
    8: (0.0, -4.8005e-01, 6.9295e-01, -4.1866e+00, 1.658e+01, -4.3193e+01, 7.1091e+01, -6.9011e+01, 3.468e+01, -6.3815e+00),
    9: (0.0, -3.5209e-01, 6.1912e-01, -1.7211e+00, 3.9792e+00, -6.1379e+00, 6.0909e+00, -3.7172e+00, 1.2691e+00, -1.8566e-01),
    10: (0.0, -1.3224e-01, 3.2881e-01, -8.5274e-01, 1.7468e+00, -2.3582e+00, 1.9787e+00, -1.0034e+00, 2.85e-01, -3.5105e-02),
    11: (-1.0, 3.3015e-01, -5.1139e-01, 6.5934e-01, -6.4034e-01, 4.371e-01, -1.84e-01, 3.8835e-02, -1.6802e-03, -4.2576e-04),
    12: (-30.0, -5.7805e-02, -3.4866e-02, 4.6702e-02, -2.2933e-02, 6.3003e-03, -1.0312e-03, 9.9318e-05, -5.1633e-06, 1.1043e-07),
    13: (-4.4928, -6.9433e-02, 2.2956e-02, -4.4333e-03, 3.1308e-04, 4.5975e-05, -1.3159e-05, 1.3308e-06, -6.23e-08, 1.0527e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313820B2/embodiment-2")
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
