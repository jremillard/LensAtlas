"""US12044829B2/embodiment-3: wide-angle lens, 7 elements, 4.68 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.68 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (221.7295, 0.53, (1.686, 18.4)),  # 1
    (-284.0909, 0.404, None),
    (INF, -0.384, None),  # 3: stop
    (2.358, 0.502, (1.529, 58)),
    (3.3769, 0.422, None),  # 5
    (6.6053, 0.348, (1.582, 30.2)),
    (6.0809, -0.059, None),
    (INF, 0.156, None),
    (24.8149, 0.85, (1.544, 56)),
    (-3.048, 0.428, None),  # 10
    (-2.4677, 0.387, (1.686, 18.4)),
    (-4.051, 0.3, None),
    (6.5095, 0.886, (1.544, 56)),
    (-7.206, 0.442, None),
    (4.3867, 0.736, (1.544, 56)),  # 15
    (1.4913, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-99.0, 2.30400427e-02, -2.78347208e-03, 1.85198795e-03, -8.53963921e-04, 1.93288726e-04, -1.61944007e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (99.0, 4.18132662e-02, -7.73281688e-03, 7.93709042e-03, -4.55544809e-03, 1.18702842e-03, -8.47660907e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.00786642, -1.22415439e-03, -8.65920734e-04, 3.70391579e-03, 4.88463552e-03, -7.26882613e-03, 3.12155863e-03, -3.54191356e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.54273356e-02, 1.36709776e-03, 1.98852889e-02, -1.96371048e-02, 8.42384729e-03, -1.5556428e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -5.15440823e-02, -7.85857061e-03, 2.55697349e-02, -6.27326805e-02, 5.66977274e-02, -2.47030584e-02, 3.52966566e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -5.93918454e-02, 1.92612456e-02, -4.36254319e-02, 3.2258075e-02, -1.02584188e-02, 1.60104346e-03, -1.94933076e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.82893717e-02, 9.38456303e-03, -2.32553986e-02, 7.38506745e-03, 6.86144166e-03, -3.96005252e-03, 5.60276878e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.76439436e-02, -4.33145868e-03, 1.60961515e-02, -1.82879476e-02, 1.14026959e-02, -3.91025605e-03, 5.78181387e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -1.01274615e-01, 9.10011044e-02, -8.24662314e-02, 8.01962682e-02, -4.77566819e-02, 1.59883445e-02, -2.77784446e-03, 1.91642867e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -6.77083509e-02, 4.4727383e-02, -4.90548758e-02, 5.28571963e-02, -3.15422491e-02, 1.07495581e-02, -2.08436786e-03, 2.11405498e-04, -8.55889589e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.90146004e-02, -3.58817202e-02, -9.39714788e-03, 2.80893157e-02, -2.2500223e-02, 1.06001539e-02, -3.26369986e-03, 6.69941959e-04, -9.05634722e-05, 7.72795303e-06, -3.76970595e-07, 8.00776906e-09, 0.0),
    14: (0.0, 1.17737853e-01, -4.00242922e-02, -2.32817318e-03, 7.04109857e-03, -3.04267406e-03, 7.50978975e-04, -1.21740405e-04, 1.33823806e-05, -9.89156642e-07, 4.70664954e-08, -1.300851e-09, 1.58432852e-11, 0.0),
    15: (0.0, -5.14499828e-02, -1.37780924e-02, 2.28876072e-02, -1.39393481e-02, 5.09563126e-03, -1.20471701e-03, 1.91954156e-04, -2.10782832e-05, 1.60111051e-06, -8.27222156e-08, 2.77592925e-09, -5.45707731e-11, 4.76956095e-13),
    16: (-3.12728, -6.30537054e-02, 2.31105281e-02, -6.04237166e-03, 1.00510318e-03, -9.40820483e-05, 2.03923636e-06, 6.28737275e-07, -8.62776038e-08, 5.5393811e-09, -2.00957731e-10, 3.95793576e-12, -3.29773599e-14, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044829B2/embodiment-3")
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
