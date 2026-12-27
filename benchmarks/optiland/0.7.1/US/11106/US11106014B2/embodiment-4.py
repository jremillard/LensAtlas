"""US11106014B2/embodiment-4: miniature camera lens, 9 elements, 5.34 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.34 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.555, None),  # 1: stop
    (1.878, 0.685, (1.513, 65.2)),
    (5.909, 0.179, None),
    (-171.22, 0.15, (1.582, 30.2)),
    (4.605, 0.253, None),  # 5
    (INF, -0.159, None),
    (3.375, 0.515, (1.564, 58.5)),
    (-14.91, 0.05, None),
    (-14.125, 0.24, (1.566, 37.4)),
    (22.134, 0.269, None),  # 10
    (-128.225, 0.18, (1.614, 26)),
    (-32.341, 0.076, None),
    (-22.946, 0.288, (1.614, 26)),
    (12.79, 0.285, None),
    (6.411, 0.694, (1.564, 58.5)),  # 15
    (18.26, 0.505, None),
    (-207.039, 0.829, (1.566, 37.4)),
    (-13.507, 0.395, None),
    (-2.373, 0.28, (1.513, 65.2)),
    (-203.252, 0.2, None),  # 20
    (INF, 0.08, (1.517, 64.2)),
    (INF, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.26171, -5.3626e-03, 7.0517e-03, -1.6216e-02, 1.8032e-02, -1.2871e-02, 4.8654e-03, -7.9846e-04, 0.0, 0.0),
    3: (7.2767, 4.9545e-03, -3.5859e-03, 8.707e-03, -2.1626e-02, 1.939e-02, -4.9141e-03, 0.0, 0.0, 0.0),
    4: (-90.0, -1.594e-04, 2.5461e-02, -3.1474e-02, 3.0958e-02, -8.6077e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-31.278, 1.1246e-02, -1.3684e-02, 4.2736e-02, -3.1126e-02, 3.2775e-02, -1.5872e-02, 1.8904e-03, 0.0, 0.0),
    7: (0.32568, -3.0145e-02, -2.2466e-02, 2.7644e-02, -1.1632e-02, 1.2146e-02, -5.0303e-03, 4.2923e-04, 0.0, 0.0),
    8: (90.0, 6.2866e-02, -2.2365e-01, 3.4532e-01, -3.3927e-01, 2.2207e-01, -8.2914e-02, 1.2555e-02, 0.0, 0.0),
    9: (5.0536, 5.3898e-02, -2.4707e-01, 4.585e-01, -4.6783e-01, 2.8272e-01, -9.1227e-02, 1.0709e-02, 0.0, 0.0),
    10: (0.0, -2.3623e-02, -9.8321e-02, 2.3631e-01, -2.7232e-01, 1.6201e-01, -4.7484e-02, 4.6219e-03, 0.0, 0.0),
    11: (-90.0, -2.0104e-02, -2.3427e-01, 2.9694e-01, -1.874e-01, 3.1255e-02, 2.0529e-02, -8.2442e-03, 0.0, 0.0),
    12: (-90.0, 6.9611e-02, -2.2475e-01, 3.0675e-01, -2.4356e-01, 1.1628e-01, -3.0301e-02, 3.2497e-03, 0.0, 0.0),
    13: (39.833, -3.6819e-02, 1.112e-01, -1.4368e-01, 1.0889e-01, -5.2464e-02, 1.4996e-02, -1.9115e-03, 0.0, 0.0),
    14: (-1.0, -1.3686e-01, 1.6329e-01, -1.6929e-01, 1.1543e-01, -5.0006e-02, 1.243e-02, -1.3008e-03, 0.0, 0.0),
    15: (4.902, -7.2617e-02, 3.4037e-02, -1.485e-02, 2.0118e-03, 7.123e-04, -4.2029e-04, 6.0018e-05, 0.0, 0.0),
    16: (28.462, -2.5765e-02, -6.0258e-05, 4.5095e-03, -1.7016e-03, 2.6319e-04, -1.6165e-05, 1.1115e-07, 0.0, 0.0),
    17: (90.0, -5.0924e-02, 7.3738e-03, -1.1537e-02, 7.9698e-03, -2.4834e-03, 4.5066e-04, -5.1237e-05, 3.4433e-06, -1.0438e-07),
    18: (-10.532, -4.5211e-02, 1.6154e-02, -1.0782e-02, 3.3644e-03, -3.9029e-04, -9.8004e-06, 6.4499e-06, -5.5111e-07, 1.5253e-08),
    19: (-1.1202, -1.8218e-02, 2.5421e-02, -1.6188e-02, 4.4237e-03, -4.4569e-04, -2.3124e-05, 9.1981e-06, -7.6476e-07, 2.1837e-08),
    20: (-90.0, 5.6696e-03, -3.8973e-03, 1.3378e-03, -3.8459e-04, 7.2546e-05, -8.6773e-06, 6.3495e-07, -2.6068e-08, 4.6551e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-4")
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
