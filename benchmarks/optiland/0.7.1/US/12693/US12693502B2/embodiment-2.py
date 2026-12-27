"""US12693502B2/embodiment-2: wide-angle lens, 8 elements, 4.8 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 4.8 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.3363, 0.8, (1.804, 46.6)),  # 1
    (4.2912, 3.031, None),
    (6.3162, 2.007, (1.821, 42.7)),
    (-21.2648, 0.915, None),
    (INF, 0.176, None),  # 5
    (-11.1111, 0.4, (1.544, 56)),
    (-9.492, -0.048, None),
    (INF, 0.15, None),  # 8: stop
    (25.3824, 0.219, (1.639, 23.5)),
    (3.5947, 0.03, None),  # 10
    (3.728, 1.019, (1.544, 56)),
    (-5.6089, 1.075, None),
    (38.7865, 0.48, (1.639, 23.5)),
    (15.7585, 0.721, None),
    (5.8644, 1.066, (1.544, 56)),  # 15
    (15.4121, 0.659, None),
    (4.7877, 0.442, (1.587, 28.3)),
    (2.1549, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.464, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (0.0, 1.5919563e-03, -6.860391e-05, 3.3265496e-06, -1.008969e-07, 1.1139482e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 2.1824154e-03, 3.6872442e-05, -4.5254305e-06, 1.0797228e-06, -2.9419832e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -5.6899662e-04, 1.9869735e-05, -9.472205e-07, -2.3846139e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.228596e-03, -1.9663624e-04, 7.4793381e-06, -1.5862432e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 5.2522394e-03, -7.5830998e-03, 2.6183087e-04, 6.6977232e-04, -1.4765327e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -7.1231178e-03, -1.2915802e-02, 6.6934004e-03, -1.1749103e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -5.2477343e-02, 4.3297934e-02, -5.427313e-02, 5.5241558e-02, -3.7661334e-02, 1.6609076e-02, -4.3933064e-03, 5.2675795e-04, 0.0, 0.0, 0.0, 0.0),
    10: (2.46366, -7.4274784e-02, 7.7387199e-02, -9.0452859e-02, 6.9687479e-02, -3.2907708e-02, 8.8325075e-03, -1.177611e-03, 5.1402255e-05, 0.0, 0.0, 0.0, 0.0),
    11: (-15.4769, 3.910044e-03, 2.4816845e-02, -4.5569529e-02, 3.9129502e-02, -1.9040759e-02, 5.308919e-03, -7.8409961e-04, 4.6923679e-05, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, -8.650912e-03, -1.220049e-03, 1.3372237e-03, -1.5022642e-03, 7.4543145e-04, -1.8491158e-04, 1.8315635e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -3.0154155e-02, 5.5494747e-03, -3.2667755e-03, 1.3390057e-03, -4.2590105e-04, 9.0166453e-05, -1.0545875e-05, 4.9688973e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -3.2623376e-02, 7.6004543e-03, -3.0081469e-03, 1.0503541e-03, -2.6747641e-04, 4.8285455e-05, -5.4260457e-06, 3.4062942e-07, -9.685023e-09, 0.0, 0.0, 0.0),
    15: (0.0, -1.026112e-02, -1.1381319e-03, 3.6710314e-04, -1.9506826e-04, 7.8103411e-05, -2.1039362e-05, 3.8465423e-06, -4.715165e-07, 3.6455617e-08, -1.5647464e-09, 2.7727081e-11, 0.0),
    16: (0.0, 7.740175e-03, -4.1801098e-03, 1.2916138e-03, -4.3267024e-04, 1.1100249e-04, -1.9597567e-05, 2.3476613e-06, -1.8769559e-07, 9.5732382e-09, -2.8106916e-10, 3.6072554e-12, 0.0),
    17: (0.0, -7.5114003e-02, 1.8604743e-02, -3.9487394e-03, 8.1065698e-04, -1.7068391e-04, 3.095429e-05, -4.0774997e-06, 3.6547777e-07, -2.1649411e-08, 8.120217e-10, -1.7501305e-11, 1.6543148e-13),
    18: (-1.0, -8.907769e-02, 2.725039e-02, -7.2943541e-03, 1.5484279e-03, -2.521075e-04, 3.0624867e-05, -2.7111848e-06, 1.7111086e-07, -7.469661e-09, 2.138902e-10, -3.6098156e-12, 2.7191718e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-2")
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
