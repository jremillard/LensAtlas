"""US8358473B2/table-19: miniature camera lens, 4 elements, 3.42 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.42 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.26715, 0.494, (1.544, 55.9)),  # 1
    (12.1239, 0.04, None),
    (INF, 0.001, None),  # 3: stop
    (2.33805, 0.23, (1.65, 21.4)),
    (1.21684, 0.577, None),  # 5
    (-2.11996, 0.509, (1.544, 55.9)),
    (-2.0169, 0.49, None),
    (1.29986, 0.667, (1.535, 56.3)),
    (1.22278, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0458604, 2.6353e-02, 5.69786e-02, -3.60552e-02, 1.38319e-01, 0.0, 0.0),
    2: (-90.0, 1.54046e-02, 2.5159e-01, -5.39697e-01, 3.58142e-01, 0.0, 0.0),
    4: (-29.9746, 1.09842e-01, -2.97333e-01, 4.12053e-01, -8.61873e-01, 0.0, 0.0),
    5: (1.55375, -2.46683e-01, 1.40807e-01, -5.6907e-01, 4.48754e-01, -1.15754e+00, 0.0),
    6: (-2.16341, -2.62391e-01, 1.40768e-01, -3.21112e-01, 1.49153e-01, 4.25407e-01, 0.0),
    7: (-0.0000000000000000582157, -4.17918e-01, 4.8233e-01, -5.21093e-01, 2.44507e-01, 0.0, 0.0),
    8: (-4.97536, -2.30419e-01, 1.06331e-01, -2.15663e-02, 3.50709e-04, 6.87662e-04, -8.5928e-05),
    9: (-3.7739, -1.531e-01, 6.70517e-02, -2.53109e-02, 6.37677e-03, -9.9247e-04, 7.57729e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-19")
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
