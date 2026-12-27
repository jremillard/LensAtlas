"""US11016270B2/embodiment-3: miniature camera lens, 7 elements, 4.38 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.38 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.486, None),  # 1: stop
    (1.825, 0.379, (1.545, 56.1)),
    (2.383, 0.043, None),
    (2.844, 0.645, (1.545, 56.1)),
    (16.406, 0.03, None),  # 5
    (4.564, 0.23, (1.669, 19.5)),
    (2.746, 0.221, None),
    (INF, 0.117, None),
    (8.499, 0.536, (1.566, 37.4)),
    (-21.503, 0.177, None),  # 10
    (21.389, 0.27, (1.669, 19.5)),
    (4.037, 0.236, None),
    (9.503, 0.572, (1.566, 37.4)),
    (-1.993, 0.535, None),
    (-3.096, 0.38, (1.534, 55.9)),  # 15
    (2.601, 0.567, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.010244, -1.3122e-02, -3.6451e-03, -2.9697e-03, -9.2494e-04, 0.0, 0.0, 0.0),
    3: (-0.05492, -1.2416e-02, -5.8616e-03, -9.3111e-04, 7.2334e-04, 0.0, 0.0, 0.0),
    4: (-0.11854, 7.5281e-03, -4.1319e-03, 1.2489e-02, -2.0739e-02, 2.3194e-02, -1.2959e-02, 2.6029e-03),
    5: (0.000000000071515, -1.2771e-01, 2.8282e-01, -3.4581e-01, 2.2032e-01, -7.294e-02, 1.0014e-02, 0.0),
    6: (0.000000002792, -2.166e-01, 3.4757e-01, -3.5519e-01, 2.0688e-01, -5.446e-02, 4.6152e-03, 0.0),
    7: (0.060779, -1.2265e-01, 1.158e-01, -5.75e-02, 1.161e-02, 9.9236e-03, -1.0063e-03, 0.0),
    9: (0.00000000028846, -3.5331e-02, -1.3832e-02, -3.6291e-02, 4.3998e-02, -3.1058e-02, 1.0299e-02, 0.0),
    10: (0.0000000000093287, -7.8766e-02, 7.4345e-02, -1.337e-01, 1.0179e-01, -7.766e-02, 4.5811e-02, -1.1026e-02),
    11: (-1.0, -2.9982e-01, 2.846e-01, -1.8881e-01, 6.3356e-02, -5.3006e-02, 4.6436e-02, -1.2976e-02),
    12: (-36.395, -2.1999e-01, 1.5317e-01, -7.6273e-02, 2.0675e-02, -3.7864e-03, 5.9615e-04, 0.0),
    13: (-29.641, 9.1701e-03, -5.7491e-02, 8.7632e-04, 1.8186e-02, -7.575e-03, -1.5255e-04, 3.3155e-04),
    14: (-4.7139, 5.8583e-02, -3.2643e-02, -3.6885e-02, 3.6019e-02, -1.1911e-02, 1.7919e-03, -1.0466e-04),
    15: (-0.97105, -4.0579e-02, -6.2546e-02, 3.5761e-02, -4.5887e-03, -5.1409e-04, 1.5985e-04, -9.8363e-06),
    16: (-8.3137, -8.2932e-02, 2.1139e-02, -3.379e-03, 2.6979e-04, 1.467e-06, -3.2802e-06, 2.5074e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016270B2/embodiment-3")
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
