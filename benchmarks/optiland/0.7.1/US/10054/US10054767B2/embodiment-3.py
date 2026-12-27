"""US10054767B2/embodiment-3: miniature camera lens, 6 elements, 3.937 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.937 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (5.169903814, 0.712, (1.544, 55.96)),
    (-45.42943691, 0.0, None),
    (INF, 0.211, None),
    (4.312166753, 0.325, (1.642, 22.46)),  # 5
    (2.817042334, 0.256, None),
    (8.362517397, 0.818, (1.544, 55.96)),
    (-18.81195994, 0.313, None),
    (-2.423440093, 0.845, (1.544, 55.96)),
    (-1.149443343, 0.05, None),  # 10
    (9.162177873, 0.375, (1.642, 22.46)),
    (-3.134369669, 0.05, None),
    (6.946440551, 0.4, (1.642, 22.46)),
    (0.98103664, 0.789, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 0.93, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-15.72532, 1.002044e-03, 1.505108e-01, -7.782919e-01, 1.825341e+00, -2.375497e+00, 1.75254e+00, -6.872584e-01, 1.112092e-01),
    3: (-90.0, -5.2491e-02, 5.038347e-02, -1.126735e-01, 1.184496e-01, -7.174435e-02, 2.219379e-02, -2.808535e-03, 0.0),
    5: (-56.33867, -1.686934e-02, -3.330964e-02, -3.729597e-02, 5.787204e-02, -3.377244e-02, 5.702894e-03, 2.280582e-04, 0.0),
    6: (-4.758089, -5.515861e-02, 5.24671e-02, -9.670282e-02, 8.998724e-02, -4.796924e-02, 1.316165e-02, -1.414714e-03, 0.0),
    7: (17.14587, -3.197501e-02, -2.159255e-02, 4.525153e-02, -5.364854e-02, 2.775821e-02, -6.319254e-03, 5.309939e-04, 0.0),
    8: (-68.48079, -3.457311e-02, -1.675423e-02, 1.847706e-02, -2.074983e-02, 1.179786e-02, -2.99855e-03, 2.829616e-04, 0.0),
    9: (-1.793537, -1.459514e-02, 3.170342e-03, -3.471447e-02, 4.179847e-02, -1.745624e-02, 3.140494e-03, -2.076534e-04, 0.0),
    10: (-1.669744, -1.343259e-02, 2.793947e-02, -5.015793e-02, 3.711693e-02, -1.207648e-02, 1.794063e-03, -9.816403e-05, 0.0),
    11: (-10.96511, -1.105515e-01, 1.28184e-01, -5.899583e-02, 1.389646e-02, -1.884601e-03, 1.370642e-04, -3.933133e-06, 0.0),
    12: (-73.87719, 8.62883e-03, 6.673158e-02, -4.046608e-02, 1.052552e-02, -1.453761e-03, 1.048481e-04, -3.116621e-06, 0.0),
    13: (-87.27465, 1.241938e-01, -7.413657e-02, 2.093288e-02, -3.311907e-03, 2.989195e-04, -1.428779e-05, 2.772602e-07, 0.0),
    14: (-4.66606, 8.444511e-03, -1.151423e-02, 2.623298e-03, -2.401538e-04, 3.592605e-06, 7.639957e-07, -3.545101e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10054767B2/embodiment-3")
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
