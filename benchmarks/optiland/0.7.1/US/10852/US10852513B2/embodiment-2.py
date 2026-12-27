"""US10852513B2/embodiment-2: miniature camera lens, 7 elements, 4.43 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.43 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.554, None),  # 1: stop
    (1.887, 0.756, (1.545, 56.1)),
    (8.455, 0.134, None),
    (6.339, 0.18, (1.669, 19.5)),
    (3.343, 0.23, None),  # 5
    (INF, 0.133, None),
    (13.662, 0.438, (1.544, 56)),
    (100.0, 0.238, None),
    (-100.0, 0.282, (1.669, 19.5)),
    (19.171, 0.326, None),  # 10
    (-100.0, 0.795, (1.544, 56)),
    (-1.741, 0.76, None),
    (-3.457, 0.251, (1.544, 56)),
    (3.008, 0.119, None),
    (-11.001, 0.352, (1.544, 56)),  # 15
    (INF, 0.201, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.79312, 1.6728e-02, 9.7564e-03, -6.251e-03, 6.2952e-03, -2.6554e-03, 6.3797e-04, 0.0, 0.0, 0.0),
    3: (35.35, -4.7339e-02, 6.9092e-02, -7.1821e-02, 4.2419e-02, -1.0729e-02, 0.0, 0.0, 0.0, 0.0),
    4: (13.223, -1.3213e-01, 1.9658e-01, -1.781e-01, 9.962e-02, -2.413e-02, 0.0, 0.0, 0.0, 0.0),
    5: (1.7904, -1.005e-01, 1.4201e-01, -9.0291e-02, 2.992e-02, 1.9594e-03, 0.0, 0.0, 0.0, 0.0),
    7: (48.154, -6.2913e-02, -2.3552e-02, 5.0269e-02, -6.833e-02, 2.7743e-02, 0.0, 0.0, 0.0, 0.0),
    8: (90.0, -9.3497e-02, 5.9074e-03, -2.6226e-02, 6.844e-02, -9.7584e-02, 5.5326e-02, -1.0528e-02, 0.0, 0.0),
    9: (-99.0, -1.9034e-01, 3.7716e-02, -1.3306e-01, 3.4398e-01, -3.586e-01, 1.6278e-01, -2.6755e-02, 0.0, 0.0),
    10: (67.456, -1.3826e-01, -6.1229e-02, 1.1407e-01, -5.5864e-02, 6.7538e-03, 1.0804e-03, 0.0, 0.0, 0.0),
    11: (-99.0, 4.0047e-03, -6.3253e-02, 1.656e-02, 1.8844e-02, -1.4739e-02, 3.7796e-03, -3.3304e-04, 0.0, 0.0),
    12: (-7.3131, -7.3076e-02, 6.4516e-02, -5.9984e-02, 3.2083e-02, -8.9707e-03, 1.3322e-03, -9.8299e-05, 2.7096e-06, 0.0),
    13: (-0.02621, -4.812e-02, -5.1982e-03, 1.1054e-02, -3.514e-03, 5.9907e-04, -6.3272e-05, 4.1628e-06, -1.5642e-07, 2.5575e-09),
    14: (-17.055, -8.7843e-02, 2.3081e-02, -1.7279e-03, -5.5234e-04, 1.6933e-04, -2.1071e-05, 1.2996e-06, -3.2046e-08, 0.0),
    15: (-58.306, -6.0267e-03, 2.4362e-03, -4.1038e-04, 3.981e-05, -2.3628e-06, 8.0768e-08, -1.1742e-09, 0.0, 0.0),
    16: (0.0, 2.4525e-02, -1.0178e-02, 1.9981e-03, -2.3942e-04, 1.8366e-05, -8.7571e-07, 2.3227e-08, -2.5437e-10, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852513B2/embodiment-2")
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
