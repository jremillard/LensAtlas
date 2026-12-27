"""US10571661B2/embodiment-6: miniature camera lens, 8 elements, 4.4 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.4 / 1.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (2.289, 0.653, (1.535, 55.4)),
    (4.328, 0.032, None),
    (2.919, 0.2, (1.664, 19.8)),
    (2.171, 0.216, None),  # 5
    (2.362, 0.484, (1.528, 55.7)),
    (5.822, 0.038, None),
    (INF, 0.408, None),
    (299.924, 0.292, (1.669, 19.4)),
    (12.005, 0.165, None),  # 10
    (-5.142, 0.509, (1.536, 55.9)),
    (-1.952, 0.078, None),
    (5.078, 0.379, (1.669, 19.4)),
    (3.691, 0.606, None),
    (1.313, 0.38, (1.513, 55.5)),  # 15
    (0.943, 0.412, None),
    (-73.141, 0.423, (1.585, 32.8)),
    (-105.51, 0.24, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.146, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14779, -1.6388e-03, 2.0932e-03, -8.8976e-03, 6.1335e-03, -3.0576e-03, 4.4047e-04, 0.0, 0.0, 0.0),
    3: (-1.1621, -2.9488e-02, -3.0149e-02, 2.2668e-02, -7.2569e-03, 6.4819e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-26.72, 1.115e-02, -7.6152e-02, 8.7425e-02, -4.3637e-02, 1.2379e-02, -1.6036e-03, 0.0, 0.0, 0.0),
    5: (-12.243, 2.2211e-04, -1.8583e-02, 2.1139e-02, 3.5214e-03, -7.5283e-03, 2.1279e-03, 0.0, 0.0, 0.0),
    6: (-9.3304, 3.3459e-02, -5.5863e-02, 3.1382e-02, -1.2839e-02, 1.5222e-03, 5.5266e-04, 0.0, 0.0, 0.0),
    7: (6.1413, -1.4677e-02, -4.4073e-03, -3.6209e-02, 3.447e-02, -1.406e-02, 2.0083e-03, 0.0, 0.0, 0.0),
    9: (-21.585, -1.2106e-01, 1.4069e-01, -2.948e-01, 2.7479e-01, -1.1531e-01, 1.8422e-02, -1.8143e-04, -9.9119e-07, 0.0),
    10: (53.179, -1.9796e-01, 3.8746e-01, -5.8217e-01, 4.5893e-01, -1.9324e-01, 4.0754e-02, -3.3415e-03, 0.0, 0.0),
    11: (9.318, -1.5561e-01, 4.9051e-01, -5.841e-01, 3.584e-01, -1.0319e-01, 2.6068e-03, 5.1856e-03, -8.1201e-04, 0.0),
    12: (-1.255, 5.3287e-02, -6.8722e-02, 5.5383e-02, -1.4582e-02, -4.7595e-03, 3.1772e-03, -4.3668e-04, 0.0, 0.0),
    13: (1.0481, 1.3206e-01, -2.541e-01, 2.1011e-01, -1.1951e-01, 4.5361e-02, -1.1179e-02, 1.6142e-03, -1.0128e-04, 0.0),
    14: (-7.0282, 4.4391e-02, -8.1188e-02, 4.2486e-02, -1.4166e-02, 2.894e-03, -3.1525e-04, 1.3864e-05, 0.0, 0.0),
    15: (-7.3562, -1.1543e-01, 8.8375e-03, 9.1538e-03, -4.1888e-03, 1.1135e-03, -2.0406e-04, 2.3929e-05, -1.5731e-06, 4.368e-08),
    16: (-4.2432, -1.0129e-01, 3.6284e-02, -9.2684e-03, 1.4209e-03, -4.8093e-05, -2.1882e-05, 3.7291e-06, -2.4045e-07, 5.7038e-09),
    17: (71.682, -7.6798e-02, 8.7437e-02, -4.5233e-02, 1.2945e-02, -2.2408e-03, 2.4098e-04, -1.5767e-05, 5.7561e-07, -9.0015e-09),
    18: (23.726, -4.7548e-02, 5.1083e-02, -2.2499e-02, 5.3539e-03, -7.7208e-04, 6.9982e-05, -3.9169e-06, 1.2409e-07, -1.7055e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-6")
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
