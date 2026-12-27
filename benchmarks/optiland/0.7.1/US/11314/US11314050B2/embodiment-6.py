"""US11314050B2/embodiment-6: miniature camera lens, 8 elements, 5.18 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.18 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.529, None),  # 1: stop
    (3.764, 0.775, (1.545, 56.1)),
    (68.551, 0.035, None),
    (2.738, 0.32, (1.66, 20.4)),
    (2.086, 0.471, None),  # 5
    (INF, -0.111, None),
    (4.782, 0.416, (1.544, 56)),
    (5.879, 0.097, None),
    (INF, 0.182, None),
    (6.442, 0.35, (1.669, 19.5)),  # 10
    (5.588, 0.124, None),
    (25.044, 1.015, (1.544, 56)),
    (-3.878, 0.129, None),
    (-1.758, 0.42, (1.669, 19.5)),
    (-2.412, 0.035, None),  # 15
    (2.057, 0.575, (1.544, 56)),
    (2.972, 0.7, None),
    (3.593, 0.5, (1.534, 55.9)),
    (1.83, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40891, 3.3195e-03, 2.3048e-04, 9.2968e-05, -4.1752e-04, 2.8403e-04, -6.6596e-05, 5.7722e-06, 0.0, 0.0),
    3: (0.0, 1.1113e-02, -1.2629e-02, 6.8236e-03, -1.4854e-03, 7.3721e-05, 2.1025e-05, -2.7842e-06, 0.0, 0.0),
    4: (0.0, -3.1787e-02, -2.3498e-03, -1.5974e-02, 1.8235e-02, -8.5165e-03, 1.8663e-03, -1.5903e-04, 0.0, 0.0),
    5: (0.0, -5.2038e-02, 7.1476e-03, -3.1423e-02, 2.8751e-02, -1.4138e-02, 3.7086e-03, -3.9415e-04, 0.0, 0.0),
    7: (-12.943, 7.4506e-04, 1.7014e-03, -3.4432e-03, -6.1897e-03, 4.3604e-03, -6.5709e-04, 0.0, 0.0, 0.0),
    8: (-20.093, -2.9018e-02, 3.5472e-03, 1.5803e-02, -3.1635e-02, 2.1525e-02, -6.3492e-03, 7.1335e-04, 0.0, 0.0),
    10: (13.233, -7.1216e-02, -1.0634e-02, 4.3691e-02, -5.3195e-02, 3.0481e-02, -8.4208e-03, 8.7183e-04, 0.0, 0.0),
    11: (-2.5167, -3.9539e-02, -5.0461e-02, 9.9711e-02, -9.0819e-02, 4.5424e-02, -1.2662e-02, 1.8326e-03, -1.0704e-04, 0.0),
    12: (0.10121, -8.0866e-03, -3.5113e-02, 2.8499e-02, 9.7406e-03, -3.2342e-02, 2.2513e-02, -7.4694e-03, 1.2358e-03, -8.2057e-05),
    13: (-0.89563, -2.3398e-02, 1.3687e-03, -6.4786e-02, 1.1358e-01, -8.5813e-02, 3.508e-02, -8.1304e-03, 1.0077e-03, -5.1815e-05),
    14: (-0.85916, 8.7465e-02, -8.0707e-02, 3.1387e-02, 2.714e-02, -3.5137e-02, 1.6729e-02, -4.1734e-03, 5.4359e-04, -2.9299e-05),
    15: (0.0, 3.416e-02, -3.9157e-02, 5.1769e-02, -3.9031e-02, 1.8658e-02, -5.5982e-03, 1.0194e-03, -1.0275e-04, 4.3939e-06),
    16: (-1.2443, -3.7578e-02, 2.0103e-03, -6.4992e-03, 5.2574e-03, -2.5081e-03, 7.4977e-04, -1.3611e-04, 1.3422e-05, -5.4142e-07),
    17: (-4.1178, 4.8746e-02, -4.965e-02, 2.1366e-02, -6.5848e-03, 1.4491e-03, -2.1962e-04, 2.1496e-05, -1.2053e-06, 2.9095e-08),
    18: (-4.4446, -1.0795e-01, 2.5107e-02, -4.8027e-03, 1.071e-03, -1.8713e-04, 2.0772e-05, -1.384e-06, 5.0918e-08, -7.9904e-10),
    19: (-0.90845, -1.3566e-01, 4.3019e-02, -1.1804e-02, 2.3715e-03, -3.146e-04, 2.6461e-05, -1.3558e-06, 3.8661e-08, -4.7173e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-6")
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
