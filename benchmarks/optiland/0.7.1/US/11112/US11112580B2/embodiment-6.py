"""US11112580B2/embodiment-6: miniature camera lens, 8 elements, 6.78 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.78 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.972, None),  # 1: stop
    (2.571, 1.184, (1.545, 56.1)),
    (12.05, 0.048, None),
    (11.446, 0.3, (1.686, 18.4)),
    (5.586, 0.378, None),  # 5
    (INF, 0.12, None),
    (15.679, 0.32, (1.686, 18.4)),
    (13.731, 0.118, None),
    (-18.105, 0.52, (1.544, 56)),
    (-14.318, -0.168, None),  # 10
    (INF, 0.248, None),
    (17.778, 0.434, (1.544, 56)),
    (53.314, 0.614, None),
    (9.946, 0.446, (1.566, 37.4)),
    (5.928, 0.255, None),  # 15
    (2.944, 0.548, (1.544, 56)),
    (6.124, 0.869, None),
    (-11.942, 0.65, (1.534, 55.9)),
    (4.15, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.55277, 2.9165e-03, 4.2391e-03, -4.1381e-03, 2.6826e-03, -9.5648e-04, 1.8061e-04, -1.4489e-05, 0.0, 0.0),
    3: (-85.643, -1.714e-02, 1.9695e-02, -8.072e-03, 6.9623e-04, 5.3165e-04, -1.6836e-04, 1.4194e-05, 0.0, 0.0),
    4: (29.35, -2.7607e-02, 2.8424e-02, -1.3998e-02, 3.649e-03, -3.2843e-04, -1.5306e-05, 2.9486e-06, 0.0, 0.0),
    5: (8.7158, -1.2345e-02, 1.2977e-02, -8.775e-03, 3.8703e-03, -1.0166e-03, 1.4978e-04, 0.0, 0.0, 0.0),
    7: (9.9768, -2.8953e-02, -2.9499e-03, 3.4292e-03, -3.9077e-03, 2.512e-03, -6.3979e-04, 5.4755e-05, 0.0, 0.0),
    8: (26.052, -1.2637e-02, -2.9335e-02, 4.1027e-02, -4.0761e-02, 2.379e-02, -7.3896e-03, 1.1582e-03, -7.2652e-05, 0.0),
    9: (-24.255, 3.2998e-02, -6.9663e-02, 9.8667e-02, -9.5407e-02, 5.4554e-02, -1.7688e-02, 3.039e-03, -2.1562e-04, 0.0),
    10: (35.996, 5.0963e-02, -9.9621e-02, 8.9448e-02, -4.4399e-02, 8.8781e-03, 1.6151e-03, -1.2416e-03, 2.4792e-04, -1.7523e-05),
    12: (-98.224, 3.7295e-02, -9.699e-02, 7.9042e-02, -3.7355e-02, 9.3968e-03, -8.843e-04, -7.929e-05, 2.2379e-05, -1.2568e-06),
    13: (-90.285, -1.9185e-03, -1.8165e-02, 5.656e-03, 1.7329e-03, -2.1627e-03, 8.123e-04, -1.4853e-04, 1.3304e-05, -4.6691e-07),
    14: (0.41119, -1.5031e-02, 8.4404e-03, -1.0099e-02, 5.8187e-03, -2.1721e-03, 5.1552e-04, -7.4441e-05, 5.9043e-06, -1.9482e-07),
    15: (-90.125, -1.0016e-02, -5.1566e-03, 3.2982e-03, -1.1951e-03, 2.2636e-04, -2.0864e-05, 6.9579e-07, 1.5001e-08, -1.0796e-09),
    16: (-1.2583, -3.0701e-02, -9.2346e-04, -1.1426e-03, 9.4452e-04, -2.9585e-04, 4.7625e-05, -4.1053e-06, 1.8061e-07, -3.1963e-09),
    17: (-21.605, 2.8547e-02, -2.3998e-02, 7.5122e-03, -1.4946e-03, 1.9357e-04, -1.6208e-05, 8.4792e-07, -2.51e-08, 3.1875e-10),
    18: (4.3954, -4.6242e-02, 7.4894e-03, -5.3039e-04, 2.4972e-05, -1.4635e-06, 1.0154e-07, -4.6408e-09, 1.1114e-10, -1.0767e-12),
    19: (-0.46164, -5.187e-02, 1.0299e-02, -1.652e-03, 1.8722e-04, -1.4112e-05, 6.778e-07, -1.9697e-08, 3.138e-10, -2.0988e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-6")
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
