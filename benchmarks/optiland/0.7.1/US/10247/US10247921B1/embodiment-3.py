"""US10247921B1/embodiment-3: miniature camera lens, 7 elements, 3.779 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.779 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (3.5145, 0.254, (1.8467, 23.78)),
    (2.5132, 0.033, None),
    (1.9298, 0.491, (1.5445, 55.99)),
    (-10.5733, 0.03, None),  # 5
    (3.5209, 0.209, (1.6713, 19.24)),
    (3.0823, 0.499, None),
    (9.8651, 0.381, (1.6713, 19.24)),
    (4.6414, 0.297, None),
    (-4.9692, 1.087, (1.5449, 55.93)),  # 10
    (-0.9686, 0.016, None),
    (19.6452, 0.416, (1.5449, 55.93)),
    (5.3208, 0.232, None),
    (6.0379, 0.2, (1.5352, 56.09)),
    (0.9944, 0.434, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.4041, -6.6009e-02, 1.8835e-02, -1.8457e-02, -1.1802e-01, 2.5465e-01, -2.0313e-01, 5.8517e-02),
    3: (-6.2615, -6.4867e-02, 3.1541e-02, -2.0363e-01, 3.7108e-01, -3.7381e-01, 1.9883e-01, -4.4309e-02),
    4: (-6.7222, 1.1053e-01, -3.7545e-02, -7.5953e-02, 2.3464e-01, -9.9454e-02, -1.0125e-01, 7.3813e-02),
    5: (88.824, 6.5577e-02, -1.6221e-01, 3.0776e-01, -2.2024e-01, 2.4292e-01, -2.5974e-01, 7.2458e-02),
    6: (0.0, -2.8373e-02, -1.9678e-01, 3.3986e-01, -4.807e-01, 5.4004e-01, -3.9614e-01, 5.6392e-02),
    7: (0.0, -8.4768e-02, 3.5015e-02, -1.8483e-01, 2.0996e-01, 5.1439e-03, -2.4912e-01, 1.3127e-01),
    8: (65.654, -1.5624e-01, 1.2462e-02, -1.5755e-02, 3.5527e-03, 1.6119e-02, -1.5782e-02, -2.3701e-03),
    9: (4.8939, -1.1078e-01, 1.4264e-02, 3.3341e-04, 3.9256e-04, 3.5181e-03, -1.3669e-04, -3.0109e-04),
    10: (7.8691, -8.9624e-04, -2.8e-04, -9.5571e-03, 1.1878e-03, 1.6478e-03, 2.4877e-04, 3.9872e-06),
    11: (-3.2361, -6.1363e-02, 2.1004e-02, -3.9157e-03, -2.6281e-05, -2.0452e-05, 1.4808e-05, 1.501e-05),
    12: (-99.168, -2.1115e-02, 4.5291e-03, -1.0069e-03, -3.4232e-04, 4.3914e-05, 9.1082e-06, -3.1208e-07),
    13: (-73.917, -2.5813e-03, -6.2851e-03, -1.0865e-04, 4.6544e-05, 3.01e-06, 8.5116e-08, 1.896e-07),
    14: (-10.614, -5.9715e-02, 9.9247e-04, 8.8938e-04, 2.5382e-05, -4.8238e-06, -9.2508e-07, -7.2336e-08),
    15: (-4.7385, -4.6809e-02, 7.5123e-03, -4.6625e-04, -1.6473e-05, 1.6631e-06, 1.5333e-07, -1.6488e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247921B1/embodiment-3")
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
