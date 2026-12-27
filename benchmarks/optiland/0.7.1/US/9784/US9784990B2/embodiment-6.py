"""US9784990B2/embodiment-6: miniature camera lens, 6 elements, 5.865 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.865 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (7.415294123, 0.98, (1.522, 56.4)),
    (8.09319088, 0.0, None),
    (INF, 0.221, None),
    (5.66634217, 1.563, (1.544, 55.96)),  # 5
    (-11.09480586, 0.927, None),
    (-1.717630262, 0.5, (1.642, 22.47)),
    (-2.910968551, 0.03, None),
    (-17.86380269, 1.451, (1.544, 55.96)),
    (-3.653819316, 0.025, None),  # 10
    (3.324994761, 0.629, (1.642, 22.47)),
    (8.531738704, 0.03, None),
    (4.158484856, 0.735, (1.642, 22.47)),
    (2.086629934, 1.288, None),
    (INF, 0.2, (1.517, 64.13)),  # 15
    (INF, 1.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.564355, -7.038659e-03, -3.121781e-05, -8.807667e-05, -5.969774e-05, 3.017221e-06, 4.30145e-06, -1.030206e-06),
    3: (0.00000000007602, -3.412654e-02, 2.565804e-03, -1.53671e-03, 6.517718e-04, -1.318713e-04, 1.19167e-05, -4.962808e-07),
    5: (0.0000004690128, -2.826543e-02, -6.368931e-04, 2.19937e-04, -5.260127e-04, 3.054776e-04, -6.551663e-05, 4.66626e-06),
    6: (-38.53899, -1.463575e-02, -1.678404e-03, -6.447841e-04, 3.425155e-04, -4.597253e-05, 5.867509e-07, 1.720163e-07),
    7: (-0.6447823, 6.1249e-03, 4.883579e-03, -1.552079e-03, 5.244909e-04, -1.130668e-04, 1.293203e-05, -5.408195e-07),
    8: (-0.6206438, 9.43379e-03, -2.587088e-03, 2.050712e-03, -6.810266e-04, 1.06988e-04, -8.193522e-06, 2.522622e-07),
    9: (-5.31021, 2.705841e-02, -1.132676e-02, 3.095691e-03, -5.54089e-04, 5.536016e-05, -2.723375e-06, 5.112022e-08),
    10: (-0.7207911, 1.673737e-02, -7.368828e-03, 2.294498e-03, -3.946628e-04, 3.750065e-05, -1.849829e-06, 3.818065e-08),
    11: (-1.912912, -4.474499e-03, -4.768722e-03, 1.594205e-03, -2.543423e-04, 2.261875e-05, -1.053786e-06, 1.982533e-08),
    12: (3.407383, 2.517171e-02, -1.101951e-02, 2.333761e-03, -3.113201e-04, 2.464584e-05, -1.028293e-06, 1.721031e-08),
    13: (0.0, 1.839988e-02, -8.188872e-03, 1.526968e-03, -1.932188e-04, 1.422273e-05, -5.269318e-07, 7.44333e-09),
    14: (-1.09224, -1.955608e-02, 2.490384e-03, -3.97304e-04, 3.998842e-05, -2.270287e-06, 6.849812e-08, -8.6175e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784990B2/embodiment-6")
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
