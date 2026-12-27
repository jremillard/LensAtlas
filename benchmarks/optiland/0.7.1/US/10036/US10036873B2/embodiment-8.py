"""US10036873B2/embodiment-8: wide-angle lens, 6 elements, 3.71 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.71 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (-117.607, 0.644, (1.544, 55.9)),  # 1
    (-3.162, 0.136, None),
    (1.756, 0.25, (1.639, 23.5)),
    (1.258, 0.227, None),
    (INF, 0.115, None),  # 5: stop
    (33.735, 0.636, (1.544, 55.9)),
    (-1.748, 0.032, None),
    (13.065, 0.279, (1.639, 23.5)),
    (3.486, 0.204, None),
    (INF, 0.573, None),  # 10
    (-1.922, 0.863, (1.544, 55.9)),
    (-0.87, 0.04, None),
    (-28.074, 0.902, (1.566, 41)),
    (1.199, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-63.058, 1.2587e-02, -4.0157e-03, 1.2648e-03, -2.139e-04, 1.5554e-05, 0.0, 0.0),
    2: (-41.638, 4.9053e-03, -5.6421e-04, 2.7012e-04, -8.5196e-05, 1.0823e-05, 0.0, 0.0),
    3: (-2.4642, 3.289e-02, -9.6933e-02, 4.991e-02, -1.6526e-02, -1.347e-02, 0.0, 0.0),
    4: (-3.7298, 3.4134e-02, 1.8788e-02, -1.0751e-01, 9.048e-02, 0.0, 0.0, 0.0),
    6: (-89.383, -2.8861e-02, 8.0538e-03, -2.77e-02, 1.7709e-02, 1.0099e-03, 1.2341e-02, 0.0),
    7: (-1.2071, -3.1538e-02, 9.8648e-03, -6.1191e-02, 2.1055e-02, 1.5287e-03, -6.1325e-03, 0.0),
    8: (-9.9323, -7.7521e-02, 1.4556e-01, -1.9921e-01, 1.4303e-01, -5.212e-02, 7.36e-03, 0.0),
    9: (-48.355, 3.4844e-02, -4.4998e-02, 6.767e-02, -7.5492e-02, 4.8895e-02, -1.622e-02, 2.1329e-03),
    11: (-2.0108, -7.7927e-02, 2.3151e-02, -2.6787e-02, 6.921e-02, -5.1915e-02, 1.7217e-02, -2.2726e-03),
    12: (-3.8716, -2.6133e-01, 2.7324e-01, -2.3096e-01, 1.2946e-01, -3.9341e-02, 5.9379e-03, -3.5192e-04),
    13: (3.2796, -2.8421e-02, 1.4022e-02, -4.4338e-03, 8.5624e-04, -9.3401e-05, 5.3214e-06, -1.239e-07),
    14: (-7.8734, -3.1158e-02, 8.4452e-03, -1.7797e-03, 2.3879e-04, -2.1595e-05, 1.1714e-06, -2.7276e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10036873B2/embodiment-8")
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
