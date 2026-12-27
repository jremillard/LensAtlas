"""US8542448B2/table-7: miniature camera lens, 5 elements, 7.96 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.96 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (4.0688, 0.8756, (1.68986, 53.2)),
    (24.5034, 0.104, None),
    (9.3035, 0.625, (1.63171, 23.3)),
    (3.872, 0.6558, None),  # 5
    (8.4124, 0.8342, (1.53112, 55.4)),
    (35.8662, 1.3253, None),
    (-4.4939, 0.9991, (1.53112, 55.4)),
    (-2.4337, 0.1, None),
    (7.305, 1.477, (1.50956, 56.5)),  # 10
    (2.3719, 1.321, None),
    (INF, 0.3, (1.51825, 64.1)),
    (INF, 1.097, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (2.2122284, -1.5057807e-03, -2.2107536e-03, -7.347493e-03, 6.0331257e-03, 2.1144551e-03, -1.0165627e-02, 7.7075002e-03, -1.9458445e-03),
    3: (17.289343, 4.7407067e-03, -5.7994622e-02, 5.8178534e-02, -2.958651e-02, 2.0636195e-02, -1.2124699e-02, 2.1349228e-03, 2.1382799e-04),
    4: (-101.01835, 1.3420775e-02, -8.0098025e-02, 8.3541109e-02, -3.7891305e-02, 2.8034089e-02, -2.0452606e-02, 5.2902791e-03, -5.9699432e-05),
    5: (0.98549655, 1.0124422e-02, -5.4319057e-02, 3.9679527e-02, -1.1224996e-02, 6.4952744e-03, -4.958992e-03, 7.2215945e-04, 1.803424e-04),
    6: (3.9531421, 8.3335023e-04, -8.9482697e-03, -9.2401559e-03, 4.9876241e-03, 4.7325528e-03, -4.9998281e-03, 2.0728521e-03, -3.637019e-04),
    7: (98.936912, 4.9939593e-03, -7.646854e-03, -6.3549072e-04, -1.4512379e-03, 1.6161319e-03, -1.049011e-03, 5.8014377e-04, -1.0568181e-04),
    8: (-15.655636, 1.1573814e-03, 3.8967214e-03, 4.9401519e-03, -5.3075985e-03, 7.5948507e-04, 1.2623058e-04, 5.9807614e-06, -2.1291657e-05),
    9: (-5.9646002, -1.2942118e-02, 2.5496719e-03, 3.0221343e-03, -1.1129269e-04, -4.212421e-04, 3.3130115e-05, -2.9970904e-06, 3.031399e-06),
    10: (-20.922784, -4.7914394e-03, -1.1877572e-02, 1.5464871e-03, -5.4590434e-05, 2.2878382e-04, -6.1714785e-05, 5.8261132e-06, -2.3414412e-07),
    11: (-7.2697237, 1.033306e-02, -2.1767729e-02, 7.9319562e-03, -1.0233669e-03, -2.8570481e-04, 1.4561774e-04, -2.5069615e-05, 1.6142387e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8542448B2/table-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
