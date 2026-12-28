"""US8599498B2/table-7: miniature camera lens, 5 elements, 4.78 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.78 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.369825, 0.742, (1.514, 56.8)),  # 1
    (-73.466279, 0.07, None),
    (1.585352, 0.305, (1.633, 23.4)),
    (0.90589, 0.344, None),
    (INF, 0.07, None),  # 5: stop
    (-48.172733, 1.068, (1.535, 56.3)),
    (-1.690411, 0.533, None),
    (4.995464, 0.355, (1.633, 23.4)),
    (4.658611, 0.921, None),
    (-2.18128, 0.366, (1.535, 56.3)),  # 10
    (-9.03569, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.586, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.503382, -7.79479e-03, -6.55346e-03, 1.78466e-03, 1.48055e-04, -2.96263e-04, 0.0, 0.0),
    2: (-98.5753, 1.10056e-04, 5.9345e-03, -7.78095e-03, 2.05751e-03, -2.55197e-04, 0.0, 0.0),
    3: (-0.370371, -8.15439e-02, 6.1663e-02, -4.08014e-02, 5.69326e-03, -7.69179e-03, 0.0, 0.0),
    4: (0.0270016, -1.68877e-01, 2.41886e-02, -2.15193e-02, -8.01246e-02, 8.10368e-02, 0.0, 0.0),
    6: (98.5753, -1.30604e-02, -2.12854e-01, 8.64194e-01, -1.82552e+00, 1.53268e+00, 0.0, 0.0),
    7: (-1.62802, -1.4594e-01, -2.4834e-02, 6.84441e-02, -1.06978e-01, 2.67007e-02, 0.0, 0.0),
    8: (-73.8931, -9.95861e-02, -6.50342e-02, 7.7815e-02, -1.94907e-02, -1.66671e-02, 7.17302e-03, 0.0),
    9: (3.46857, -9.92647e-02, -3.12987e-02, 7.16008e-02, -4.42569e-02, 1.24135e-02, -1.31004e-03, 0.0),
    10: (0.168191, -2.05305e-02, -6.4037e-03, 8.19318e-03, -1.22946e-03, 1.67017e-04, 3.88966e-05, -1.18201e-05),
    11: (14.0256, -6.57721e-02, 5.92159e-03, -8.80514e-04, 1.42304e-04, -5.50847e-05, -7.72666e-06, 6.61565e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8599498B2/table-7")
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
