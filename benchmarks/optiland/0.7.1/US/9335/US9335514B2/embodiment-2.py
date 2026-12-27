"""US9335514B2/embodiment-2: miniature camera lens, 5 elements, 1.29 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.29 / 1.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.909, 0.377, (1.544, 55.9)),  # 1
    (46.419, 0.338, None),
    (INF, 0.008, None),  # 3: stop
    (12.561, 0.378, (1.544, 55.9)),
    (-1.065, 0.066, None),  # 5
    (-3.955, 0.15, (1.639, 23.5)),
    (1.557, 0.047, None),
    (-4.29, 0.575, (1.544, 55.9)),
    (-0.425, 0.03, None),
    (0.877, 0.28, (1.535, 55.7)),  # 10
    (0.357, 0.375, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.162, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (61.554, 3.3339e-01, -1.0947e-01, -9.1547e-02, 6.6984e-01, -7.1071e-01, 3.8784e-01, -4.0866e-02),
    2: (90.0, 7.2362e-01, 1.0321e-02, -8.3536e+00, 5.5731e+01, -1.5856e+02, 2.2502e+02, -1.3609e+02),
    4: (7.7712, -6.5889e-01, 2.0026e+01, -5.9105e+02, 7.9877e+03, -5.5871e+04, 1.6602e+05, -1.0036e+05),
    5: (-2.732, -2.9914e+00, 2.8465e+01, -4.3556e+02, 4.484e+03, -2.7864e+04, 9.3271e+04, -1.2947e+05),
    6: (45.014, -5.8772e+00, 4.4935e+01, -4.7183e+02, 3.8366e+03, -1.8843e+04, 5.1491e+04, -5.9571e+04),
    7: (-74.563, -4.6319e-01, -2.2086e+00, 5.1258e+00, -2.4781e+00, 1.0313e-01, 8.7363e-02, -2.0845e+00),
    8: (13.947, 1.7464e+00, -8.5015e+00, 9.6284e+00, 4.9798e+01, -1.8619e+02, 2.4901e+02, -1.2798e+02),
    9: (-4.0076, -2.3657e+00, 1.1635e+01, -4.2412e+01, 9.54e+01, -9.7813e+01, 3.5946e+01, -2.1978e+00),
    10: (-7.7352, -5.9616e-01, 6.8964e-01, -2.318e+00, 6.3188e+00, -9.072e+00, 6.7183e+00, -1.999e+00),
    11: (-3.7238, -6.4353e-01, 1.1964e+00, -2.3234e+00, 3.2857e+00, -2.8982e+00, 1.3816e+00, -2.6867e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335514B2/embodiment-2")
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
