"""US9857561B2/table-14: miniature camera lens, 7 elements, 3.684 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.684 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (99.06263299, 2.101, (1.565, 58)),  # 1
    (8.829804924, 5.065, None),
    (55.70112526, 1.316, (1.565, 58)),
    (7.752636402, 3.199, None),
    (35.45196447, 23.075, (1.65, 21.4)),  # 5
    (-21.30507093, 0.002, None),
    (INF, 0.158, None),  # 7: stop
    (12.41061341, 2.312, (1.565, 58)),
    (-21.29807343, 0.08, None),
    (-37.84759857, 0.834, (1.65, 21.4)),  # 10
    (8.806452604, 0.05, None),
    (8.80742895, 1.363, (1.565, 58)),
    (40.0149077, 0.05, None),
    (7.480745211, 7.075, (1.565, 58)),
    (17.351616, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 4.026, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.919318, 4.24766e-07, 2.080573e-09, 9.658306e-12, 2.704754e-14, 2.952767e-17, 7.430414e-21),
    2: (-0.1405389, -4.99537e-05, -3.354328e-08, 1.010496e-09, 1.446774e-12, -6.070679e-13, -3.855499e-15),
    3: (17.06991, 5.153428e-06, 1.432362e-08, 1.249485e-10, -2.665978e-12, -5.105564e-13, -2.033842e-15),
    4: (0.0001580582, -7.075981e-06, 4.497197e-07, 9.469497e-09, -1.160629e-10, -2.505745e-24, -4.937198e-24),
    5: (-39.56866, -6.120494e-05, -1.346512e-06, -1.895981e-08, -1.209104e-10, 7.420894e-13, -3.43956e-24),
    6: (-0.9162426, 1.47617e-05, 1.571123e-06, 5.661046e-09, 1.23074e-09, -4.278254e-21, -4.56206e-24),
    8: (0.07599765, 2.828924e-05, -1.036311e-07, 1.999043e-08, 1.339701e-09, -1.824198e-21, -4.560987e-24),
    9: (4.487851, -7.118416e-05, -1.162191e-06, -2.155973e-08, 5.323149e-10, -3.749945e-21, -4.569563e-24),
    10: (2.488811, 1.689807e-05, -9.454532e-07, -3.999305e-08, -2.146793e-09, -2.162647e-21, -4.559688e-24),
    11: (-0.3036132, -1.558853e-05, -8.322245e-07, -4.805272e-08, -1.027888e-09, -3.546067e-21, -4.597333e-24),
    12: (-0.3135609, -1.220809e-05, -1.042059e-06, -2.407248e-08, -1.556643e-09, -2.324709e-21, -4.537688e-24),
    13: (38.27212, 1.645309e-04, 1.355869e-06, -1.687238e-08, -4.020373e-10, -3.21273e-21, -4.559773e-24),
    14: (0.05628935, -3.189535e-05, 1.027985e-06, -5.950357e-09, -1.317765e-10, -9.085016e-22, -4.564323e-24),
    15: (13.98782, 7.071486e-04, 8.782169e-06, -4.758941e-08, 3.833475e-08, -2.847951e-21, -4.563326e-24),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-14")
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
