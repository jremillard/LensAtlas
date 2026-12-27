"""US11314050B2/embodiment-3: miniature camera lens, 8 elements, 9.54 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.54 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.689, None),  # 1: stop
    (4.425, 0.932, (1.545, 56.1)),
    (9.25, 0.103, None),
    (4.628, 0.316, (1.66, 20.4)),
    (4.562, 0.767, None),  # 5
    (13.308, 0.353, (1.686, 18.4)),
    (10.301, 0.473, None),
    (-37.267, 0.3, (1.686, 18.4)),
    (-113.361, 0.02, None),
    (33.431, 1.18, (1.522, 62.2)),  # 10
    (-14.926, 0.921, None),
    (-4.409, 0.5, (1.686, 18.4)),
    (-4.4, -0.281, None),
    (INF, 0.301, None),
    (3.262, 0.683, (1.562, 44.6)),  # 15
    (3.976, 2.711, None),
    (15.486, 0.6, (1.582, 30.2)),
    (4.005, 1.0, None),
    (INF, 0.17, (1.517, 64.2)),
    (INF, 0.458, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.2367, 1.744e-03, 4.4393e-05, 2.5039e-05, -1.6161e-05, 4.7207e-06, -6.9892e-07, 4.4634e-08, 0.0, 0.0),
    3: (-16.065, -1.5332e-02, 6.4677e-03, -1.9054e-03, 3.9134e-04, -5.0477e-05, 3.6088e-06, -9.9422e-08, 0.0, 0.0),
    4: (-0.9246, -1.8156e-02, 4.5492e-03, -9.9599e-04, 1.674e-04, -1.5303e-05, 5.664e-07, 8.4122e-09, 0.0, 0.0),
    5: (0.31206, -5.2127e-03, -9.7079e-04, 5.5239e-04, -1.7321e-04, 3.2272e-05, -3.3755e-06, 1.4404e-07, 0.0, 0.0),
    6: (-45.855, -5.4129e-03, -7.5981e-04, 3.0438e-05, -6.6168e-05, 2.0557e-05, -2.3067e-06, 9.5954e-08, 0.0, 0.0),
    7: (1.5211, -8.418e-03, -8.6287e-04, 3.3014e-04, -1.849e-04, 5.2671e-05, -5.9524e-06, 2.3942e-07, 0.0, 0.0),
    8: (30.68, -1.5592e-03, -5.4576e-03, 2.5428e-03, -7.6838e-04, 1.5602e-04, -1.8866e-05, 1.1895e-06, -3.0498e-08, 0.0),
    9: (90.0, 1.5834e-02, -1.8156e-02, 7.4926e-03, -1.7592e-03, 2.4631e-04, -1.9917e-05, 8.0428e-07, -1.0224e-08, 0.0),
    10: (-99.0, 1.9309e-02, -1.7157e-02, 7.0032e-03, -1.6547e-03, 2.3182e-04, -1.8441e-05, 6.6755e-07, 2.669e-09, -6.3507e-10),
    11: (5.4086, -6.4954e-03, 2.9081e-03, -1.2264e-03, 2.6099e-04, -2.7716e-05, 5.7284e-07, 1.8475e-07, -1.8792e-08, 5.7839e-10),
    12: (-0.79118, 1.2804e-02, 6.6261e-04, -1.1605e-03, 3.5409e-04, -6.2401e-05, 7.1689e-06, -5.184e-07, 2.1138e-08, -3.7013e-10),
    13: (-1.2475, 2.9456e-03, 2.2626e-03, -1.113e-03, 2.7912e-04, -4.3803e-05, 4.4773e-06, -2.8144e-07, 9.6832e-09, -1.384e-10),
    15: (-1.12, -9.6758e-03, 8.446e-04, -4.2216e-04, 1.1298e-04, -1.8414e-05, 1.8669e-06, -1.1556e-07, 3.9714e-09, -5.748e-11),
    16: (-1.3169, 2.0007e-03, -2.2602e-03, 3.7777e-04, -4.1739e-05, 3.1912e-06, -1.6495e-07, 5.439e-09, -1.0229e-10, 8.295e-13),
    17: (1.758, -2.5336e-02, 3.2655e-03, -3.3965e-04, 2.6851e-05, -1.4296e-06, 4.8282e-08, -9.8613e-10, 1.1104e-11, -5.2956e-14),
    18: (-1.0917, -2.6457e-02, 3.5164e-03, -3.7128e-04, 2.7761e-05, -1.4134e-06, 4.735e-08, -9.9034e-10, 1.165e-11, -5.8565e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-3")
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
