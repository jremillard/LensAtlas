"""USRE46710E/embodiment-5: miniature camera lens, 7 elements, 5.14 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.14 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.217, None),  # 1: stop
    (2.71621, 0.26, (1.64, 23.3)),
    (2.15101, 0.103, None),
    (2.27786, 0.986, (1.535, 56.3)),
    (-15.8059, 0.254, None),  # 5
    (-35.2609, 0.465, (1.64, 23.3)),
    (5.5814, 0.348, None),
    (8.0565, 0.605, (1.544, 55.9)),
    (-7.688, 0.325, None),
    (-1.68451, 0.32, (1.64, 23.3)),  # 10
    (-2.05421, 0.05, None),
    (-96.5726, 0.552, (1.535, 56.3)),
    (-1.99441, 0.327, None),
    (-15.6316, 0.838, (1.535, 56.3)),
    (1.64243, 0.8, None),  # 15
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.504, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.94307, 4.22104e-03, 8.18256e-03, -3.62816e-03, -1.93304e-04, 2.80938e-04, 0.0),
    3: (-8.14898, 1.39545e-04, 8.94243e-03, -3.89932e-03, 1.41567e-03, -3.6543e-04, 0.0),
    4: (-5.17435, -1.99725e-02, 3.1827e-02, -3.03093e-02, 1.18767e-02, 4.04056e-04, -1.51237e-03),
    5: (-1.0, -4.26316e-02, 1.32633e-04, 4.11359e-03, -9.59248e-03, 5.85395e-03, -1.38569e-03),
    6: (5.0, -8.41662e-02, 4.43291e-02, -3.09328e-02, 1.64999e-02, -5.11371e-03, 7.32908e-04),
    7: (-2.16226, -6.27225e-02, 3.20621e-02, -1.39033e-02, 3.77507e-03, -9.82407e-04, 1.60044e-04),
    8: (-1.0, -2.88931e-02, -9.55481e-03, 3.69341e-03, -1.22723e-03, -3.32053e-04, 1.55299e-04),
    9: (-15.498, 3.11743e-03, -2.02378e-02, 3.30187e-03, 1.79869e-04, 1.9928e-05, -2.07325e-05),
    10: (-1.99409, 1.08699e-01, -8.35968e-02, 4.29345e-02, -1.53165e-02, 3.52109e-03, -3.86084e-04),
    11: (-2.3249, 3.61596e-02, -2.70048e-02, 1.27475e-02, -3.94726e-03, 7.97045e-04, -6.933e-05),
    12: (-1.0, -3.72783e-02, 1.39695e-02, -2.98708e-03, 3.54044e-04, -3.32583e-06, -3.15763e-06),
    13: (-6.70032, -6.14237e-03, 1.04363e-04, 4.00709e-03, -1.3102e-03, 1.63771e-04, -7.55243e-06),
    14: (-10.0, -3.17134e-02, 2.82142e-03, 1.22184e-05, 2.92989e-05, 3.22859e-07, -4.49776e-07),
    15: (-6.56116, -1.96973e-02, 2.81696e-03, -3.51826e-04, 2.71673e-05, -1.38977e-06, 3.37955e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46710E/embodiment-5")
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
