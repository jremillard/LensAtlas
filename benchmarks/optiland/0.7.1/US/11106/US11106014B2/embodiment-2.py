"""US11106014B2/embodiment-2: miniature camera lens, 9 elements, 3.77 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.77 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.242, 0.285, (1.532, 57.1)),  # 1
    (7.445, 0.078, None),
    (INF, 0.032, None),  # 3: stop
    (8.204, 0.276, (1.532, 57.1)),
    (-8.969, 0.121, None),  # 5
    (-9.386, 0.353, (1.532, 57.1)),
    (-2.838, 0.01, None),
    (5.085, 0.248, (1.642, 22.5)),
    (2.071, 0.611, None),
    (8.843, 0.194, (1.686, 18.4)),  # 10
    (7.231, 0.324, None),
    (-3.736, 0.456, (1.532, 57.1)),
    (-1.169, 0.01, None),
    (25.243, 0.286, (1.582, 30.2)),
    (-98.351, 0.029, None),  # 15
    (13.422, 0.348, (1.566, 37.4)),
    (2.718, 0.422, None),
    (2.259, 0.257, (1.562, 44.6)),
    (1.136, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 20
    (INF, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.57139, -8.1648e-02, -1.6653e-02, -3.7456e-02, 4.7251e-02, -1.116e-02, 0.0, 0.0),
    2: (12.246, -1.613e-01, 2.6571e-02, 4.1303e-02, -3.1717e-02, 1.1829e-02, 0.0, 0.0),
    4: (33.193, -9.9241e-02, 8.2021e-02, 2.0706e-02, -7.9155e-02, 3.0756e-02, 0.0, 0.0),
    5: (53.579, -8.8595e-03, 8.3954e-02, -1.463e-01, 6.5515e-02, 2.1891e-03, 0.0, 0.0),
    6: (57.437, 1.6006e-02, 2.3483e-02, -1.4233e-01, 1.3117e-01, -3.0672e-02, 0.0, 0.0),
    7: (-26.976, -8.5272e-02, -1.0867e-02, 7.3429e-03, -3.5119e-04, -7.5949e-04, 0.0, 0.0),
    8: (1.684, -1.4034e-01, 2.5843e-02, -1.8428e-03, -1.3941e-02, 8.7614e-03, 0.0, 0.0),
    9: (0.25612, -2.0986e-01, 1.8259e-01, -2.0047e-01, 1.3345e-01, -5.0916e-02, 8.4877e-03, 0.0),
    10: (29.219, -1.7208e-01, 1.8288e-01, -3.0834e-01, 2.8042e-01, -1.4122e-01, 2.8694e-02, 0.0),
    11: (1.182, -2.0231e-01, 2.5255e-01, -3.3674e-01, 2.3805e-01, -9.1168e-02, 1.4837e-02, 0.0),
    12: (1.5306, -1.8937e-01, 4.4734e-01, -4.5443e-01, 2.2045e-01, -4.1067e-02, -2.6657e-03, 1.3776e-03),
    13: (-1.0607, 1.1838e-01, -7.191e-02, 6.0233e-02, -6.4281e-02, 4.139e-02, -1.2604e-02, 1.4922e-03),
    14: (-55.358, 1.1045e-01, -1.3826e-01, 8.9071e-02, -4.0925e-02, 1.2111e-02, -2.2419e-03, 1.9245e-04),
    15: (79.432, -7.6997e-03, 6.2112e-02, -8.5837e-02, 4.8806e-02, -1.3989e-02, 1.9919e-03, -1.1229e-04),
    16: (-96.68, 1.0687e-01, -1.1623e-01, 2.028e-02, 1.3576e-02, -6.7297e-03, 1.0952e-03, -6.175e-05),
    17: (-1.3452, 6.4156e-02, -1.5016e-01, 8.8318e-02, -2.9776e-02, 5.9978e-03, -6.71e-04, 3.2002e-05),
    18: (-6.1261, -2.3574e-01, 7.8743e-02, -9.7518e-03, -1.6515e-04, 1.7355e-04, -1.7088e-05, 5.4414e-07),
    19: (-4.0887, -1.6521e-01, 6.1945e-02, -1.2721e-02, 1.7203e-03, -1.6558e-04, 1.0337e-05, -2.9971e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-2")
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
