"""US10908393B2/embodiment-2: wide-angle lens, 7 elements, 2.64 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.64 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.067, 0.3, (1.544, 56)),  # 1
    (2.26, 0.47, None),
    (2.641, 0.52, (1.544, 56)),
    (-4.327, 0.242, None),
    (INF, -0.171, None),  # 5: stop
    (3.329, 0.654, (1.542, 62.9)),
    (-2.991, 0.208, None),
    (13.549, 0.205, (1.671, 19.5)),
    (2.307, 0.125, None),
    (1.787, 0.25, (1.544, 56)),  # 10
    (2.176, 0.545, None),
    (135.388, 0.468, (1.544, 56)),
    (-1.648, 0.215, None),
    (1.632, 0.25, (1.543, 45.6)),
    (0.765, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.412, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.20881, 1.6364e-01, -2.2177e-01, 2.1815e-01, -1.6758e-01, 1.0211e-01, -4.725e-02, 1.5038e-02, -2.8306e-03, 2.3242e-04),
    2: (2.4584, 2.3028e-01, -2.7502e-01, 3.1575e-01, -4.2706e-01, 5.6626e-01, -5.6706e-01, 3.5759e-01, -1.3124e-01, 2.3008e-02),
    3: (-2.9839, -1.2195e-02, -4.564e-02, -1.4706e-01, 2.7632e-01, -2.8373e-01, 9.1234e-02, 1.0204e-01, -8.0465e-02, 1.4414e-02),
    4: (-56.179, -1.5035e-01, 2.677e-01, -1.2492e+00, 3.9744e+00, -7.9112e+00, 9.8023e+00, -7.3024e+00, 2.9979e+00, -5.1806e-01),
    6: (-10.428, 4.1409e-02, -6.0104e-03, 6.2745e-02, -2.1785e-02, 3.9062e-02, 6.9117e-02, -8.5625e-02, -1.1682e-01, 1.2808e-01),
    7: (2.1571, 2.777e-02, -1.1757e-01, 1.0442e-01, 1.1243e-02, 5.0201e-02, 1.8291e-02, -1.3733e-01, -6.9919e-02, 1.7376e-01),
    8: (90.0, 1.2824e-01, -4.4973e-01, 4.6608e-01, -2.6446e-01, 3.5351e-02, 2.2404e-02, -3.2174e-02, -3.4001e-02, 2.9213e-02),
    9: (2.2854, -2.5086e-02, 1.8988e-01, -9.1926e-01, 1.458e+00, -3.4768e-01, -2.0909e+00, 3.1627e+00, -1.9345e+00, 4.514e-01),
    10: (-16.536, -6.4741e-02, 1.6141e-01, -2.1417e-01, 4.9751e-01, -1.3585e+00, 2.2334e+00, -2.0479e+00, 1.0032e+00, -2.0975e-01),
    11: (-35.985, 1.347e-01, -9.472e-01, 3.3215e+00, -7.4773e+00, 1.1259e+01, -1.1217e+01, 7.0548e+00, -2.5197e+00, 3.8699e-01),
    12: (-12.276, 1.1007e-01, -1.3173e-01, -2.7053e-01, 6.5165e-01, -3.9074e-01, -2.0846e-01, 3.9069e-01, -1.9341e-01, 3.3591e-02),
    13: (-4.262, 2.5273e-01, -1.5376e-01, -6.597e-01, 1.5257e+00, -1.5023e+00, 8.3357e-01, -2.7449e-01, 5.0606e-02, -4.0427e-03),
    14: (-29.626, 4.8795e-02, -5.3151e-01, 6.0419e-01, -3.2604e-01, 1.0064e-01, -1.8593e-02, 2.0116e-03, -1.1531e-04, 2.6037e-06),
    15: (-4.5274, -1.1709e-01, -5.4822e-02, 1.2568e-01, -9.2618e-02, 3.8877e-02, -9.9787e-03, 1.5372e-03, -1.3003e-04, 4.6316e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-2")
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
