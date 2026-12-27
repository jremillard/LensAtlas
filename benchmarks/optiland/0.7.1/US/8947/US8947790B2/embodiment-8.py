"""US8947790B2/embodiment-8: miniature camera lens, 5 elements, 3.5 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.5 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.288, None),  # 1: stop
    (1.503, 0.402, (1.544, 55.9)),
    (2.608, 0.13, None),
    (2.041, 0.241, (1.64, 23.3)),
    (2.154, 0.45, None),  # 5
    (-5.425, 0.37, (1.544, 55.9)),
    (-2.858, 0.55, None),
    (-34.039, 0.335, (1.614, 25.6)),
    (15.875, 0.115, None),
    (1.58, 0.806, (1.544, 55.9)),  # 10
    (1.248, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.043274, -2.0343e-02, 1.0873e-01, -2.1607e-01, 3.288e-01, -2.2744e-01, 2.397e-02, 5.6346e-02),
    3: (-19.814, -3.3188e-02, -1.5106e-01, 7.2642e-01, -1.3745e+00, 1.2733e+00, -4.3679e-01, 2.9635e-04),
    4: (-0.73261, -2.7565e-01, -1.001e-01, 6.7924e-01, -1.1167e+00, 1.0051e+00, -3.836e-01, -2.4039e-02),
    5: (-2.2559, -1.2137e-01, -9.2568e-02, 2.9793e-01, -1.723e-02, -2.9019e-01, 2.1726e-01, -1.7098e-10),
    6: (-14.007, -1.0482e-01, -2.1701e-01, -2.0038e-01, 2.0858e+00, -5.0415e+00, 5.2714e+00, -1.913e+00),
    7: (-3.6637, -9.4905e-02, -7.3743e-02, -5.8281e-01, 1.9119e+00, -2.6606e+00, 1.7493e+00, -4.0712e-01),
    8: (-30.0, 3.4597e-01, -6.0658e-01, 5.7503e-01, -3.9187e-01, 1.5651e-01, -3.0552e-02, 1.9696e-03),
    9: (-30.0, 1.5307e-01, -1.7931e-01, 9.0775e-02, -3.8196e-02, 1.2246e-02, -2.165e-03, 1.4997e-04),
    10: (-2.9153, -3.3573e-01, 2.0217e-01, -7.2026e-02, 1.6714e-02, -2.431e-03, 1.9964e-04, -7.0633e-06),
    11: (-3.6926, -1.501e-01, 8.5286e-02, -3.8385e-02, 1.1312e-02, -1.9639e-03, 1.7937e-04, -6.6242e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8947790B2/embodiment-8")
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
