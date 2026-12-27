"""US11099359B2/embodiment-6: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4051, None),  # 1: stop
    (1.6983, 0.8298, (1.546, 54.11)),
    (12.6966, 0.0864, None),
    (-28.321, 0.214, (1.666, 20.37)),
    (11.3489, 0.3347, None),  # 5
    (INF, 0.4495, (1.666, 20.37)),
    (INF, 0.3077, None),
    (-3.5822, 0.5432, (1.546, 54.11)),
    (-1.5324, 0.036, None),
    (502.0653, 0.4576, (1.666, 20.37)),  # 10
    (18.6734, 0.1832, None),
    (3.0615, 0.4251, (1.546, 54.11)),
    (1.2061, 0.4885, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.9419, 6.7181e-03, 8.6914e-02, -2.9197e-01, 5.8061e-01, -7.1048e-01, 5.1775e-01, -2.1038e-01, 3.6164e-02, 0.0),
    3: (-0.6, -9.3404e-02, 6.9442e-02, 1.5058e-02, -1.1171e-01, 3.9022e-02, 8.4116e-02, -7.9657e-02, 2.026e-02, 0.0),
    4: (-0.6, -1.1879e-01, 2.5032e-01, -9.6613e-02, -2.2532e-01, 3.8119e-01, -2.1802e-01, 4.6927e-02, 0.0, 0.0),
    5: (-99.0, -5.9431e-02, 1.2877e-01, 4.2953e-01, -2.0704e+00, 4.1929e+00, -4.6408e+00, 2.742e+00, -6.7054e-01, 0.0),
    6: (21.8756, -1.7667e-01, 2.5042e-01, -1.0796e+00, 2.4971e+00, -3.3092e+00, 2.3166e+00, -6.6114e-01, 0.0, 0.0),
    7: (-14.7928, -1.1441e-01, 4.4185e-02, -7.5708e-02, 2.044e-02, 9.3624e-02, -1.0967e-01, 5.1264e-02, -9.2956e-03, 0.0),
    8: (1.2755, -7.8034e-02, 1.5278e-01, -2.0066e-02, -5.1957e-01, 9.5468e-01, -7.6327e-01, 2.9966e-01, -4.7615e-02, 0.0),
    9: (-1.0125, 8.2846e-02, -1.5366e-01, 8.1333e-02, 6.3965e-02, -1.2416e-01, 8.3984e-02, -2.658e-02, 3.215e-03, 0.0),
    10: (-6.0, 2.6464e-01, -5.2926e-01, 4.2307e-01, -1.7841e-01, 5.754e-03, 3.452e-02, -1.874e-02, 4.6451e-03, -4.6955e-04),
    11: (-6.0, 3.3178e-01, -5.9608e-01, 5.2573e-01, -3.0398e-01, 1.1826e-01, -3.0365e-02, 4.9023e-03, -4.4819e-04, 1.7595e-05),
    12: (-1.2395, -1.719e-01, -7.1353e-02, 1.2723e-01, -6.4758e-02, 1.7816e-02, -2.93e-03, 2.8775e-04, -1.5561e-05, 3.5562e-07),
    13: (-5.3961, -1.5675e-01, 6.9743e-02, -2.862e-02, 1.2854e-02, -4.4595e-03, 9.7786e-04, -1.2724e-04, 9.006e-06, -2.6726e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-6")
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
