"""US11487088B2/embodiment-5: wide-angle lens, 7 elements, 4.94 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.94 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.9726, 0.4, (1.545, 56.1)),  # 1
    (4.2274, 0.183, None),
    (INF, 0.137, None),  # 3: stop
    (8.587, 0.747, (1.544, 56)),
    (-4.3107, -0.124, None),  # 5
    (INF, 0.154, None),
    (7.2717, 0.274, (1.669, 19.5)),
    (3.2837, 0.6, None),
    (4.4977, 0.307, (1.587, 28.3)),
    (4.0205, 0.314, None),  # 10
    (-7.8603, 0.536, (1.566, 37.4)),
    (10.4273, 0.097, None),
    (3.9703, 1.02, (1.544, 56)),
    (-1.6405, 0.24, None),
    (14.5071, 0.662, (1.534, 55.9)),  # 15
    (1.2542, 1.043, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.00540449, -1.10865728e-02, -1.69718548e-02, 1.68077278e-02, -1.3950977e-02, 5.09567969e-03, -6.08549819e-04, 0.0, 0.0, 0.0),
    2: (7.26621, -3.77669321e-02, -6.14215554e-03, -4.80579369e-03, -6.43845614e-06, 1.75033041e-03, -4.6119331e-04, 0.0, 0.0, 0.0),
    4: (5.71304, -2.39533682e-02, -7.65623216e-03, 3.17057821e-03, -8.81844206e-04, 1.02336319e-03, -7.73137428e-05, 0.0, 0.0, 0.0),
    5: (0.0, 2.73195582e-02, -8.86678573e-02, 1.07656829e-01, -8.77842832e-02, 4.48817197e-02, -1.28756088e-02, 1.58228684e-03, 0.0, 0.0),
    7: (0.0, 2.2822901e-03, -3.09248117e-02, 3.13051993e-02, -2.01404953e-02, 5.96003953e-03, -3.86473505e-04, -1.19176921e-04, 0.0, 0.0),
    8: (0.0, -3.94222169e-02, 3.44974445e-02, -3.47285913e-02, 2.20408772e-02, -9.58337432e-03, 2.45295457e-03, -2.84764739e-04, 0.0, 0.0),
    9: (-95.0, 4.17300416e-02, -1.24276229e-01, 1.04336338e-01, -4.41930034e-02, -6.07597975e-04, 8.41135169e-03, -3.03837186e-03, 3.42555594e-04, 0.0),
    10: (0.0, -2.91405221e-02, -2.0234759e-02, 6.08782673e-03, 1.05572192e-02, -1.12920617e-02, 4.83342501e-03, -1.05562796e-03, 1.02418887e-04, -1.82051366e-06),
    11: (0.0, 4.36884639e-02, -8.72317845e-02, 9.20176367e-02, -6.77801981e-02, 3.70785293e-02, -1.38676949e-02, 3.17915954e-03, -3.94684367e-04, 2.01949261e-05),
    12: (0.0, 8.24194856e-03, -8.23522361e-02, 4.44827311e-02, -1.38487502e-02, 2.85184813e-03, -3.30187109e-04, 1.54433017e-05, 1.73633655e-08, 0.0),
    13: (0.0, 1.89329058e-02, -2.82432233e-02, 1.37528298e-02, -4.08288852e-03, 6.75679797e-04, -6.10052303e-05, 2.82144786e-06, -5.23554633e-08, 0.0),
    14: (-7.14374, -3.69412992e-02, 6.00316427e-02, -2.38814463e-02, 4.76271281e-03, -5.49088177e-04, 3.72134266e-05, -1.37830356e-06, 2.15094521e-08, 2.59404148e-13),
    15: (0.0, -6.16761174e-02, 6.15307148e-03, 1.76769554e-03, -5.28924264e-04, 6.13866223e-05, -3.74753443e-06, 1.18871313e-07, -1.54718552e-09, 0.0),
    16: (-4.30919, -4.12321579e-02, 1.17186578e-02, -2.33252625e-03, 3.15486219e-04, -2.86169923e-05, 1.6946327e-06, -6.2513554e-08, 1.30195816e-09, -1.16890212e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487088B2/embodiment-5")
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
