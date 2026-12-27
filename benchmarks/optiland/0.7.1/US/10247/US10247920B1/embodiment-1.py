"""US10247920B1/embodiment-1: miniature camera lens, 7 elements, 3.811 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.811 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.556, 0.209, (1.6713, 19.24)),
    (1.2445, 0.124, None),
    (2.2416, 0.591, (1.5445, 55.99)),
    (-14.0593, 0.03, None),  # 5
    (2.5719, 0.211, (1.6713, 19.24)),
    (2.2832, 0.429, None),
    (10.2337, 0.541, (1.6713, 19.24)),
    (4.4022, 0.294, None),
    (-6.6821, 0.844, (1.7292, 54.67)),  # 10
    (-1.1134, 0.02, None),
    (-34.396, 0.21, (1.5388, 56.07)),
    (16.3233, 0.282, None),
    (21.4265, 0.314, (1.7292, 54.67)),
    (1.4028, 0.727, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.7701, -6.0566e-02, -5.5555e-03, 6.6154e-02, -2.1068e-01, 2.8729e-01, -2.3413e-01, 8.6362e-02),
    3: (-3.8171, -7.2268e-02, -2.6174e-02, -1.3368e-01, 5.27e-01, -6.9188e-01, 3.5676e-01, -6.5021e-02),
    4: (-12.044, 4.0278e-02, -1.3888e-01, 1.2186e-01, 1.4812e-01, -1.2005e-01, -1.3869e-01, 6.8575e-02),
    5: (66.833, -4.3392e-02, -1.4755e-01, 5.2109e-01, -5.2998e-01, 1.3722e-01, -5.0572e-02, 4.134e-02),
    6: (0.0, -5.0503e-02, -1.8603e-01, 4.8112e-01, -4.8327e-01, 2.3892e-01, -3.0442e-01, 1.786e-01),
    7: (0.0, -5.9778e-02, -3.9961e-02, 3.6482e-03, 1.7454e-01, -8.0353e-02, -2.7534e-01, 2.167e-01),
    8: (-99.679, -1.1837e-01, -1.7185e-02, -1.6902e-02, 4.4861e-02, 3.3771e-02, -3.2255e-02, 4.1651e-03),
    9: (4.9986, -9.3433e-02, 1.071e-03, 2.0443e-03, 5.7154e-04, 2.0281e-03, -9.481e-04, -6.8549e-05),
    10: (2.4541, 1.0565e-02, 2.3722e-02, -8.8638e-03, -2.5639e-04, 8.9912e-04, 2.2495e-05, -8.3986e-05),
    11: (-3.5315, -6.4096e-02, 3.1051e-02, -7.151e-04, -3.7586e-04, -7.7126e-05, -1.7515e-05, 7.0311e-06),
    12: (99.03, -2.2199e-02, -1.2247e-03, -6.0537e-04, -3.1191e-04, 1.2525e-05, 8.4907e-06, 1.5681e-06),
    13: (-2.874, 8.5138e-04, 4.2291e-04, -1.5827e-05, 8.8098e-07, 5.8478e-08, -2.2027e-07, -1.0164e-07),
    14: (-99.035, 2.3227e-04, -7.1841e-04, 2.9306e-05, 7.4232e-06, 1.2153e-07, -1.3949e-07, -9.694e-09),
    15: (-8.8397, -2.1004e-02, 2.5167e-03, -2.5361e-04, -2.6215e-06, 8.5393e-07, 1.5174e-07, -2.7444e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247920B1/embodiment-1")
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
