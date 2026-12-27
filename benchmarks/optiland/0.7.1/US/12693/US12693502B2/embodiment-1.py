"""US12693502B2/embodiment-1: miniature camera lens, 8 elements, 5.39 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.39 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.9433, 0.6, (1.806, 41)),  # 1
    (4.9599, 2.349, None),
    (6.5392, 2.519, (1.802, 44.3)),
    (-37.6142, 0.929, None),
    (3.625, 0.504, (1.544, 56)),  # 5
    (4.4253, 0.505, None),
    (INF, 0.392, None),  # 7: stop
    (-58.8235, 0.215, (1.669, 19.5)),
    (5.0432, 0.263, None),
    (INF, -0.233, None),  # 10
    (3.842, 1.301, (1.544, 56)),
    (-5.3764, 0.858, None),
    (20.0238, 0.48, (1.639, 23.5)),
    (-131.5777, 0.366, None),
    (17.222, 0.79, (1.566, 37.4)),  # 15
    (6.449, 0.797, None),
    (4.4695, 0.629, (1.614, 25.6)),
    (2.3685, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.439, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    5: (0.0, -6.1160191e-03, -7.1944236e-04, -1.5738498e-04, 6.7742165e-05, -2.6728641e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -8.6857155e-03, -1.9164832e-03, 2.7216241e-04, 1.9967322e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -3.5749008e-02, 1.8783507e-02, -1.9342293e-02, 1.5567317e-02, -1.002295e-02, 4.6916125e-03, -1.3242262e-03, 1.6220838e-04, 0.0, 0.0, 0.0, 0.0),
    9: (3.51782, -1.0371081e-01, 1.1195731e-01, -1.0650722e-01, 7.1162899e-02, -3.2073249e-02, 9.3108816e-03, -1.5758824e-03, 1.1798911e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-36.4784, -1.3423878e-02, 3.7939077e-02, -3.8523241e-02, 2.3866461e-02, -9.3538676e-03, 2.2589503e-03, -3.0628265e-04, 1.7836267e-05, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, -1.8090242e-02, 1.8916323e-03, -8.6943956e-04, 5.6154708e-04, -1.9286288e-04, 2.9607678e-05, -1.3428219e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -2.2435841e-02, -7.9189425e-03, 3.7667854e-03, -1.8888109e-03, 8.7814724e-04, -2.3776301e-04, 3.1714584e-05, -1.6193043e-06, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -5.476369e-03, -1.4935913e-02, 6.978639e-03, -3.0704498e-03, 1.2593214e-03, -3.3581265e-04, 5.1247139e-05, -4.0554413e-06, 1.2869912e-07, 0.0, 0.0, 0.0),
    15: (0.0, -1.1528032e-03, -5.6129903e-03, 4.0763443e-04, -3.6543141e-04, 3.099825e-04, -8.5771394e-05, 8.1553433e-06, 4.3131898e-07, -1.4327414e-07, 9.973717e-09, -2.2641765e-10, 0.0),
    16: (0.0, -1.4606913e-02, 1.0228693e-02, -6.2631647e-03, 2.1774085e-03, -4.8303683e-04, 7.2343968e-05, -7.4478819e-06, 5.2076485e-07, -2.3620184e-08, 6.2594376e-10, -7.3455745e-12, 0.0),
    17: (0.0, -8.038765e-02, 2.4806651e-02, -6.2834724e-03, 1.2384605e-03, -1.888542e-04, 2.3506968e-05, -2.4467833e-06, 2.0150791e-07, -1.1977754e-08, 4.6774142e-10, -1.0601243e-11, 1.051968e-13),
    18: (-1.0, -8.5185709e-02, 2.8896439e-02, -8.3249112e-03, 1.8331684e-03, -3.017835e-04, 3.6715162e-05, -3.2620551e-06, 2.0805454e-07, -9.2507484e-09, 2.7178775e-10, -4.7372026e-12, 3.706487e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-1")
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
