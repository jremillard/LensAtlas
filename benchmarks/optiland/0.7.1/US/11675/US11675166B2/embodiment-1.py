"""US11675166B2/embodiment-1: miniature camera lens, 8 elements, 5.47 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.47 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2189, None),  # 1: stop
    (3.1512, 0.4268, (1.546, 56.11)),
    (2.8681, 0.1151, None),
    (2.9202, 1.0227, (1.546, 56.11)),
    (-11.9609, 0.03, None),  # 5
    (3.3248, 0.32, (1.666, 20.4)),
    (2.0585, 0.6129, None),
    (446.2625, 0.5368, (1.546, 56.11)),
    (-8.0372, 0.3702, None),
    (-2.1822, 0.35, (1.678, 19.25)),  # 10
    (-2.8995, 0.03, None),
    (1111.1444, 0.45, (1.57, 37.32)),
    (-10.2649, 0.03, None),
    (2.4399, 0.5064, (1.546, 56.11)),
    (2.8336, 0.6485, None),  # 15
    (2.6854, 0.4932, (1.536, 55.74)),
    (1.6999, 0.7296, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1877, -2.0246e-02, -2.4977e-03, -2.4464e-03, 3.9406e-03, -3.5543e-03, 1.7719e-03, -4.8005e-04, 6.7513e-05, -3.8961e-06),
    3: (-0.0607, -4.6466e-02, -1.6508e-02, 8.4087e-04, 9.0566e-03, -5.9915e-03, 1.9716e-03, -3.8128e-04, 4.2101e-05, -2.0794e-06),
    4: (0.0151, -1.7542e-02, -1.3592e-02, -9.8924e-04, 7.8563e-03, -3.3753e-03, 4.0255e-04, 6.3342e-05, -2.031e-05, 1.4402e-06),
    5: (-13.2152, 1.4705e-02, -5.2619e-03, -1.1523e-02, 1.5069e-02, -9.2367e-03, 3.2832e-03, -6.8897e-04, 7.9673e-05, -3.9444e-06),
    6: (0.7508, -5.5062e-02, 3.0799e-02, -4.1126e-02, 3.9846e-02, -2.5657e-02, 1.0539e-02, -2.6605e-03, 3.8156e-04, -2.4154e-05),
    7: (-0.0204, -7.5889e-02, 4.4674e-02, -4.5135e-02, 4.0547e-02, -2.7859e-02, 1.3106e-02, -3.9502e-03, 6.889e-04, -5.3126e-05),
    8: (-49.007, -1.4028e-02, 6.7594e-05, 4.3718e-03, -1.3998e-02, 1.7151e-02, -1.1783e-02, 4.7369e-03, -1.0458e-03, 9.7787e-05),
    9: (-12.2178, -1.9571e-02, -4.5538e-03, 1.2664e-02, -2.2059e-02, 2.0155e-02, -1.0906e-02, 3.6259e-03, -6.8452e-04, 5.5644e-05),
    10: (-0.8724, 2.6723e-02, -5.8393e-03, -1.1082e-03, 6.6956e-03, -6.9742e-03, 3.9625e-03, -1.2336e-03, 1.9607e-04, -1.2493e-05),
    11: (0.1461, 7.1194e-03, 1.4022e-03, 2.5078e-03, -1.8493e-03, 8.0432e-04, -2.8666e-04, 8.032e-05, -1.275e-05, 7.953e-07),
    12: (-90.3244, 5.2175e-03, -7.954e-04, -1.2714e-04, -2.4e-04, 8.5785e-05, -1.3709e-05, 4.2305e-07, 1.4671e-07, -9.9254e-09),
    13: (0.0896, 5.7061e-20, -1.4959e-27, -1.703e-33, 1.0161e-39, -3.2244e-46, 6.0316e-53, -6.7718e-60, 4.1905e-67, -1.1155e-74),
    14: (-4.2469, 7.7939e-03, -1.3517e-02, 2.6977e-03, -5.1965e-04, -2.8291e-05, 7.0539e-05, -1.9279e-05, 2.1547e-06, -8.8896e-08),
    15: (-3.0684, 1.7346e-02, -1.1523e-02, -3.2441e-04, 1.1702e-03, -3.606e-04, 5.8113e-05, -5.5195e-06, 2.9329e-07, -6.7208e-09),
    16: (-13.3603, -6.3528e-02, 4.2239e-03, 4.1777e-03, -1.5394e-03, 2.6963e-04, -2.7585e-05, 1.6736e-06, -5.5855e-08, 7.9101e-10),
    17: (-4.6706, -5.8748e-02, 1.4103e-02, -2.5931e-03, 2.7812e-04, -8.0935e-06, -1.3523e-06, 1.5558e-07, -6.5516e-09, 1.0358e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11675166B2/embodiment-1")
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
