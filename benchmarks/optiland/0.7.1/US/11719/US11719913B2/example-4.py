"""US11719913B2/example-4: miniature camera lens, 7 elements, 5.41 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.5547, 0.3789, (1.546, 56.11)),  # 1
    (2.2391, 0.0734, None),
    (2.2829, 0.8692, (1.546, 56.11)),
    (25.6037, 0.0678, None),
    (INF, -0.05, None),  # 5: stop
    (3.4442, 0.25, (1.678, 19.25)),
    (2.4006, 0.5478, None),
    (39.3003, 0.5303, (1.546, 56.11)),
    (622.0682, 0.2332, None),
    (7.2457, 0.4384, (1.666, 20.4)),  # 10
    (6.1318, 0.4254, None),
    (14.2844, 0.8484, (1.546, 56.11)),
    (-2.3215, 0.6037, None),
    (-3.7096, 0.4, (1.536, 55.74)),
    (3.0955, 0.1812, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.8122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.3465, -6.9885e-03, -7.3474e-03, 1.8183e-03, 3.7826e-03, -4.3727e-03, 2.1127e-03, -5.225e-04, 6.5071e-05, -3.2804e-06),
    2: (-1.5904, 9.5048e-03, -5.7954e-02, 3.9345e-02, -1.5561e-02, 4.7044e-03, -1.0513e-03, 1.9538e-04, -2.9624e-05, 2.0742e-06),
    3: (-0.6941, 1.5257e-02, -3.7305e-02, 1.1117e-02, 7.3161e-03, -8.5644e-03, 4.3647e-03, -1.2508e-03, 1.8846e-04, -1.1555e-05),
    4: (40.2054, 1.0146e-02, -1.2147e-02, 5.4625e-04, 5.1527e-03, -4.984e-03, 2.7842e-03, -9.4544e-04, 1.744e-04, -1.3155e-05),
    6: (3.1006, -5.8488e-02, 2.2898e-02, -5.0586e-02, 8.5957e-02, -8.555e-02, 5.2097e-02, -1.9245e-02, 3.9524e-03, -3.4753e-04),
    7: (0.1663, -5.5668e-02, 2.3599e-02, -1.5981e-02, 1.9319e-02, -1.5698e-02, 7.2926e-03, -1.7336e-03, 1.3987e-04, 8.3842e-06),
    8: (85.7638, -1.8103e-02, 2.6254e-02, -6.8797e-02, 9.7946e-02, -9.3799e-02, 5.8579e-02, -2.2851e-02, 5.0328e-03, -4.7588e-04),
    9: (99.0, -5.3319e-02, 3.1257e-02, -7.635e-03, -3.35e-02, 4.627e-02, -3.1107e-02, 1.1964e-02, -2.4982e-03, 2.1986e-04),
    10: (8.7501, -1.1051e-01, 7.4636e-02, -7.0083e-02, 5.347e-02, -3.1061e-02, 1.1221e-02, -2.125e-03, 1.6191e-04, -7.0817e-07),
    11: (-16.9718, -8.5343e-02, 4.9714e-02, -3.9627e-02, 2.7876e-02, -1.4595e-02, 4.9055e-03, -9.6736e-04, 1.0233e-04, -4.5292e-06),
    12: (-43.3927, -2.9951e-02, 3.5325e-03, -7.5435e-03, 4.9451e-03, -1.2016e-03, -7.9944e-05, 8.9928e-05, -1.4691e-05, 7.6609e-07),
    13: (-16.2213, -1.0385e-01, 8.6061e-02, -5.9482e-02, 2.7308e-02, -7.9516e-03, 1.4757e-03, -1.6967e-04, 1.1001e-05, -3.0681e-07),
    14: (-1.574, -7.0193e-02, 2.5404e-02, -5.2982e-03, 9.731e-04, -1.4415e-04, 1.4593e-05, -9.1699e-07, 3.2203e-08, -4.8434e-10),
    15: (-18.0955, -4.0876e-02, 1.305e-02, -2.9392e-03, 4.3919e-04, -4.4529e-05, 3.0086e-06, -1.3036e-07, 3.3797e-09, -4.1567e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11719913B2/example-4")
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
