"""US10191252B2/embodiment-5: miniature camera lens, 8 elements, 4.36 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.36 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (1.898, 0.618, (1.545, 56.1)),
    (5.967, 0.216, None),
    (32.829, 0.23, (1.671, 19.5)),
    (5.95, 0.044, (1.485, 53.2)),  # 5
    (6.093, 0.514, (1.544, 56)),
    (-16.053, 0.434, None),
    (6.262, 0.286, (1.671, 19.5)),
    (5.661, 0.318, None),
    (-3.912, 0.481, (1.584, 28.2)),  # 10
    (-1.568, 0.055, None),
    (9.901, 0.367, (1.671, 19.5)),
    (3.067, 0.396, None),
    (22.572, 0.32, (1.544, 56)),
    (2.045, 0.15, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.08442, -1.6743e-02, 6.1971e-02, -2.5723e-01, 5.82e-01, -8.0766e-01, 6.8662e-01, -3.4829e-01, 9.6354e-02, -1.1144e-02),
    3: (-18.084, -1.7671e-02, 7.6497e-02, -4.5836e-01, 1.2402e+00, -1.9505e+00, 1.8488e+00, -1.0311e+00, 3.0941e-01, -3.8339e-02),
    4: (-37.458, -3.5699e-02, -2.5595e-02, 3.2957e-03, 1.2063e-01, -3.0402e-01, 3.957e-01, -2.81e-01, 9.9193e-02, -1.3428e-02),
    5: (-0.6, 6.0767e-03, -6.7372e-01, 3.2225e+00, -7.639e+00, 1.0015e+01, -7.5073e+00, 3.1493e+00, -6.7478e-01, 5.6485e-02),
    6: (-90.0, 2.1919e-01, -2.8393e+00, 1.3821e+01, -3.3284e+01, 4.4732e+01, -3.5344e+01, 1.6283e+01, -4.0294e+00, 4.1172e-01),
    7: (-21.311, -6.9165e-02, 4.3024e-02, -4.6999e-02, 4.1304e-02, -4.8105e-02, 3.3838e-02, -7.1159e-03, -2.3823e-03, 8.2024e-04),
    8: (-1.0, -1.6932e-01, 1.3975e-01, -4.8866e-01, 1.0145e+00, -1.2435e+00, 9.0118e-01, -3.7901e-01, 8.4437e-02, -7.6092e-03),
    9: (-0.16779, -1.0831e-01, -4.648e-02, 1.6676e-01, -3.4514e-01, 4.5539e-01, -3.5983e-01, 1.6106e-01, -3.6914e-02, 3.3269e-03),
    10: (-21.368, -4.1538e-02, 1.9065e-01, -4.6731e-01, 5.7741e-01, -4.3318e-01, 2.0658e-01, -6.386e-02, 1.1631e-02, -9.173e-04),
    11: (-10.873, -1.4783e-01, 3.5645e-01, -5.8079e-01, 5.6269e-01, -3.291e-01, 1.1542e-01, -2.3495e-02, 2.5393e-03, -1.1207e-04),
    12: (-1.0, -1.3122e-02, -7.1094e-02, 4.6661e-03, 3.8062e-02, -2.6288e-02, 5.3152e-03, 5.1498e-04, -2.8926e-04, 2.4994e-05),
    13: (-1.2351, -9.9742e-02, -1.5118e-03, 6.094e-03, 2.7301e-03, -3.4494e-03, 1.2004e-03, -1.9879e-04, 1.6092e-05, -5.1032e-07),
    14: (-1.0, -1.708e-01, -1.7331e-02, 6.4633e-02, -3.1081e-02, 7.5051e-03, -1.0368e-03, 8.1867e-05, -3.3605e-06, 5.2871e-08),
    15: (-7.9326, -1.3723e-01, 4.4809e-02, -3.0215e-03, -2.7383e-03, 1.0412e-03, -1.7616e-04, 1.5763e-05, -7.0075e-07, 1.1605e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 4: 6, 5: 8, 6: 10, 7: 12, 8: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10191252B2/embodiment-5")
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
