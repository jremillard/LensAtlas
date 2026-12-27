"""US9857559B2/embodiment-9: miniature camera lens, 6 elements, 5.39 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.39 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.573, 0.701, (1.544, 55.9)),  # 1
    (14.442, 0.03, None),
    (INF, 0.035, None),  # 3: stop
    (20.523, 0.23, (1.64, 23.3)),
    (2.801, 0.205, None),  # 5
    (4.656, 0.627, (1.544, 55.9)),
    (10.2, 0.369, None),
    (-2.203, 0.312, (1.64, 23.3)),
    (-2.056, 0.02, None),
    (3.015, 0.423, (1.544, 55.9)),  # 10
    (2.193, 1.342, None),
    (-3.362, 0.335, (1.544, 55.9)),
    (-13.323, 0.3, None),
    (INF, 0.248, (1.517, 64.2)),
    (INF, 0.284, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.15938, -3.0064e-03, -1.1847e-02, 4.3493e-02, -8.7587e-02, 7.9586e-02, -3.1141e-02),
    2: (-1.0, -8.5161e-02, 1.3785e-01, -5.1007e-02, -1.6474e-01, 1.8818e-01, -6.0328e-02),
    4: (50.0, -1.834e-01, 3.5461e-01, -2.9619e-01, -3.0832e-03, 1.6181e-01, -6.3255e-02),
    5: (-17.368, -8.173e-02, 2.0355e-01, -2.0253e-01, 7.5013e-02, 4.1353e-02, 4.8036e-03),
    6: (-1.0, -1.3796e-01, 2.2564e-02, -3.6063e-02, 3.9396e-02, -1.5963e-02, 2.3924e-02),
    7: (-17.905, -5.6314e-02, -5.6031e-02, 2.5376e-02, 6.839e-03, -1.9731e-02, 7.9007e-03),
    8: (-0.057047, 2.065e-01, -4.3862e-01, 4.4203e-01, -3.7871e-01, 1.2956e-01, -1.6345e-02),
    9: (0.22861, 1.2002e-01, -1.7839e-01, 1.3955e-01, -9.1401e-02, 2.1203e-02, 4.2147e-04),
    10: (-29.176, -2.0159e-01, 7.2189e-02, -3.558e-02, 2.6949e-02, -1.7776e-03, -8.0824e-03),
    11: (-16.78, -9.6619e-02, 1.5125e-02, 2.5022e-02, -1.5739e-02, 6.5065e-03, -1.4646e-03),
    12: (-2.17, -8.6852e-02, 7.0946e-03, -5.4877e-03, 2.8245e-04, 4.5206e-04, 4.2584e-05),
    13: (47.066, -6.936e-02, 6.957e-03, -2.7817e-03, 4.0376e-04, 6.1874e-05, -3.0979e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857559B2/embodiment-9")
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
