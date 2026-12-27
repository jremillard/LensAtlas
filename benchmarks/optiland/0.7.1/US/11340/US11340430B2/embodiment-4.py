"""US11340430B2/embodiment-4: miniature camera lens, 10 elements, 6.92 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.92 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.804, 0.34, (1.698, 16.3)),  # 1
    (5.116, 0.714, None),
    (INF, -0.664, None),  # 3: stop
    (2.668, 0.96, (1.544, 56)),
    (14.739, 0.052, None),  # 5
    (11.579, 0.3, (1.632, 23.4)),
    (5.785, 0.554, None),
    (22.214, 0.32, (1.679, 18.4)),
    (14.967, 0.09, None),
    (-26.198, 0.456, (1.544, 56)),  # 10
    (-14.277, 0.05, None),
    (-13.221, 0.336, (1.544, 56)),
    (-14.91, 0.061, None),
    (25.075, 0.488, (1.544, 56)),
    (-84.415, 0.727, None),  # 15
    (11.455, 0.483, (1.566, 37.4)),
    (6.404, 0.197, None),
    (2.672, 0.595, (1.544, 56)),
    (5.221, 1.286, None),
    (-11.835, 0.6, (1.544, 56)),  # 20
    (4.446, 0.4, None),
    (INF, 0.224, (1.517, 64.2)),
    (INF, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 2.3116e-03, -5.3226e-04, 5.9465e-05, -1.2959e-05, 1.0253e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 1.7773e-03, -6.3132e-04, 1.16e-04, -3.998e-05, 4.4559e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-0.5943, 1.9916e-03, 2.8058e-03, -2.075e-03, 1.1612e-03, -3.5204e-04, 5.6453e-05, -4.3988e-06, 0.0, 0.0),
    5: (-99.0, -1.3812e-02, 1.3767e-02, -5.2656e-03, 7.254e-04, 9.2161e-05, -3.8291e-05, 2.6164e-06, 0.0, 0.0),
    6: (29.591, -2.2832e-02, 2.0383e-02, -9.1391e-03, 2.2915e-03, -2.4965e-04, 9.1996e-06, 4.4867e-08, 0.0, 0.0),
    7: (7.8245, -1.0574e-02, 9.519e-03, -5.7311e-03, 2.2703e-03, -4.8411e-04, 6.2907e-05, 0.0, 0.0, 0.0),
    8: (-99.0, -2.579e-02, -1.5441e-03, 2.2248e-03, -1.9584e-03, 1.0015e-03, -1.9472e-04, 1.1509e-05, 0.0, 0.0),
    9: (25.537, -1.0209e-02, -2.356e-02, 2.9653e-02, -2.4979e-02, 1.2569e-02, -3.4972e-03, 5.1034e-04, -3.1014e-05, 0.0),
    10: (7.0724, 2.076e-02, -3.285e-02, 3.6832e-02, -2.9761e-02, 1.4315e-02, -3.8706e-03, 5.5089e-04, -3.2281e-05, 0.0),
    11: (0.0, 1.6339e-02, -5.2186e-02, 7.9685e-02, -6.8943e-02, 3.5732e-02, -1.124e-02, 2.0956e-03, -2.1226e-04, 8.9387e-06),
    12: (0.0, 1.3474e-02, -4.6993e-02, 6.9915e-02, -5.6023e-02, 2.5088e-02, -6.0816e-03, 6.6376e-04, -2.1497e-06, -3.6439e-06),
    13: (36.0, 3.1888e-02, -5.212e-02, 3.6698e-02, -1.2394e-02, -8.0381e-04, 2.1544e-03, -7.2762e-04, 1.0668e-04, -5.9743e-06),
    14: (72.427, 2.0976e-02, -4.2634e-02, 1.829e-02, 8.6839e-04, -5.0707e-03, 2.4128e-03, -5.2277e-04, 5.5078e-05, -2.2856e-06),
    15: (0.0, -4.4671e-03, -3.2101e-03, -5.2196e-03, 5.5854e-03, -2.6644e-03, 7.1343e-04, -1.0684e-04, 8.3002e-06, -2.6039e-07),
    16: (11.457, -1.6882e-04, 2.0457e-03, -4.5158e-03, 2.2684e-03, -6.4763e-04, 1.125e-04, -1.1735e-05, 6.7426e-07, -1.6316e-08),
    17: (-20.082, -2.2377e-02, 1.0414e-02, -5.1324e-03, 1.6029e-03, -3.3026e-04, 4.3506e-05, -3.4492e-06, 1.486e-07, -2.6619e-09),
    18: (-1.0553, -2.6287e-02, 1.3096e-03, -9.0966e-04, 3.8499e-04, -9.1871e-05, 1.243e-05, -9.307e-07, 3.61e-08, -5.6881e-10),
    19: (-7.4031, 1.9358e-02, -1.3864e-02, 3.7053e-03, -6.4989e-04, 7.5563e-05, -5.6923e-06, 2.6635e-07, -6.9974e-09, 7.833e-11),
    20: (3.5331, -3.7321e-02, 4.3071e-03, -2.1549e-04, 2.2528e-05, -3.383e-06, 2.7952e-07, -1.2493e-08, 2.9408e-10, -2.8987e-12),
    21: (-0.44334, -3.6468e-02, 5.6082e-03, -7.3519e-04, 7.0988e-05, -4.6463e-06, 1.9688e-07, -5.1459e-09, 7.5484e-11, -4.7959e-13),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-4")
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
