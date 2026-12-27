"""US10247919B1/embodiment-1: miniature camera lens, 7 elements, 3.805 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.5294, 0.209, (1.6713, 19.24)),
    (1.2243, 0.092, None),
    (2.5453, 0.64, (1.713, 53.94)),
    (-66.344, 0.03, None),  # 5
    (3.1957, 0.211, (1.6713, 19.24)),
    (2.7825, 0.428, None),
    (8.6807, 0.476, (1.6713, 19.24)),
    (4.6434, 0.286, None),
    (-6.8868, 0.997, (1.5352, 56.09)),  # 10
    (-0.9412, 0.02, None),
    (-89.9308, 0.251, (1.5352, 56.09)),
    (13.1596, 0.21, None),
    (7.193, 0.445, (1.7292, 54.67)),
    (1.2607, 0.536, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.5397, -5.8372e-02, -3.6689e-02, 5.6846e-02, -2.1235e-01, 2.8547e-01, -2.2786e-01, 9.2736e-02),
    3: (-3.5835, -6.2518e-02, -5.6798e-02, -1.8728e-01, 5.241e-01, -6.6125e-01, 3.9082e-01, -6.9261e-02),
    4: (-13.51, 5.2405e-02, -6.8789e-02, 5.4378e-02, 1.3553e-01, -1.0181e-01, -1.2073e-01, 1.0714e-01),
    5: (-64.992, -9.266e-04, -1.0182e-01, 4.6172e-01, -4.7403e-01, 1.8118e-01, -9.978e-02, 1.1998e-02),
    6: (0.0, -2.8457e-02, -1.8159e-01, 4.2994e-01, -5.229e-01, 3.0136e-01, -2.4217e-01, 4.4471e-02),
    7: (0.0, -5.6281e-02, -4.2619e-02, -2.7005e-02, 1.2441e-01, -6.2924e-02, -2.0253e-01, 1.7153e-01),
    8: (-90.628, -1.1363e-01, -1.3222e-02, -1.9556e-02, 3.8284e-02, 2.6081e-02, -3.5865e-02, 1.0105e-02),
    9: (5.5962, -9.194e-02, 2.267e-03, 2.6701e-03, 8.5761e-04, 2.1253e-03, -9.7428e-04, -1.5892e-04),
    10: (2.0685, 1.1294e-02, 2.3567e-02, -8.9164e-03, -2.8377e-04, 8.912e-04, 1.5606e-05, -8.2183e-05),
    11: (-3.019, -6.6996e-02, 3.1011e-02, -7.2084e-04, -3.574e-04, -7.5404e-05, -1.5719e-05, 6.7671e-06),
    12: (-77.364, -1.3122e-02, 5.6551e-04, -3.5115e-04, -2.9539e-04, 1.1436e-05, 7.1617e-06, 9.3652e-07),
    13: (-40.639, -2.8196e-03, 9.4032e-05, -3.2307e-05, -9.2471e-07, 6.1873e-07, -6.8426e-08, -4.5136e-08),
    14: (-47.304, -6.632e-03, -3.9292e-04, 7.4702e-05, 6.6486e-06, -6.6629e-07, -3.4289e-07, -5.3715e-08),
    15: (-7.4888, -1.9328e-02, 2.5012e-03, -2.667e-04, -2.7166e-06, 9.4671e-07, 1.6538e-07, -2.7094e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247919B1/embodiment-1")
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
