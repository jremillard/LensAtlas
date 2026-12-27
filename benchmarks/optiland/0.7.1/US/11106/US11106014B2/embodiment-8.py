"""US11106014B2/embodiment-8: wide-angle lens, 9 elements, 4.14 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.14 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.157, 0.312, (1.537, 55.5)),  # 1
    (-3.415, 0.014, None),
    (2.176, 0.443, (1.544, 56)),
    (3.787, 0.149, None),
    (INF, 0.276, None),  # 5: stop
    (-37.821, 0.681, (1.537, 55.5)),
    (-2.678, -0.281, None),
    (INF, 0.444, None),
    (-7.966, 0.18, (1.66, 20.4)),
    (-17.506, 0.03, None),  # 10
    (-11.216, 0.18, (1.689, 17.3)),
    (20.325, 0.044, None),
    (-24.328, 0.18, (1.532, 57.1)),
    (-22.815, 0.472, None),
    (-2.993, 0.625, (1.566, 37.4)),  # 15
    (-19.01, 0.01, None),
    (2.491, 0.634, (1.537, 55.5)),
    (-2.939, 0.289, None),
    (2.519, 0.612, (1.544, 56)),
    (1.073, 0.8, None),  # 20
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.529, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-20.499, 1.9487e-02, -5.8484e-03, 3.2223e-03, -6.446e-04, 5.1696e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-28.509, 1.9645e-02, -5.9809e-03, 7.7861e-03, -2.7532e-03, 4.7769e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-1.193, -1.1491e-02, -1.4028e-02, 1.8567e-02, -7.6355e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.6832, -6.1493e-02, 2.6446e-02, -1.9324e-02, 3.8211e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (99.0, -2.5858e-02, -1.5817e-02, 7.1211e-03, -1.563e-02, 4.3061e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-0.0052427, -4.8194e-02, 1.2386e-02, -1.1588e-02, 4.7365e-04, 3.9157e-04, 0.0, 0.0, 0.0, 0.0),
    9: (6.4951, -9.1494e-02, 1.6496e-02, -1.0201e-03, -7.8888e-03, 6.5928e-03, -1.2917e-03, 0.0, 0.0, 0.0),
    10: (98.912, 7.0026e-03, -4.0577e-02, 5.5546e-02, -3.4773e-02, 1.0099e-02, -1.1184e-03, 0.0, 0.0, 0.0),
    11: (0.0, 1.5252e-02, -5.1854e-02, 6.9114e-02, -4.3983e-02, 1.2951e-02, -1.4268e-03, 0.0, 0.0, 0.0),
    12: (0.0, -2.0018e-02, -2.9583e-02, 1.3815e-02, 3.63e-03, -3.5258e-03, 6.1758e-04, 0.0, 0.0, 0.0),
    13: (67.098, 3.7531e-02, -6.742e-02, 2.788e-02, 7.7351e-03, -8.5949e-03, 2.2732e-03, -2.0642e-04, 0.0, 0.0),
    14: (98.931, 3.4611e-02, -5.5327e-02, 4.6374e-02, -2.3442e-02, 6.8651e-03, -1.0602e-03, 6.796e-05, 0.0, 0.0),
    15: (-10.314, 1.3163e-02, -4.8748e-03, 3.7309e-03, -6.4182e-03, 5.068e-03, -1.9492e-03, 3.5565e-04, -2.4784e-05, 0.0),
    16: (45.598, -1.894e-01, 1.2216e-01, -5.5865e-02, 1.609e-02, -2.1961e-03, 2.5336e-05, 2.3583e-05, -1.6968e-06, 0.0),
    17: (-15.709, 3.6131e-02, 4.8581e-03, -1.7916e-02, 8.0368e-03, -1.8651e-03, 2.548e-04, -2.0465e-05, 8.9322e-07, -1.6368e-08),
    18: (-1.0, 2.5753e-01, -1.3019e-01, 3.5802e-02, -6.4497e-03, 7.9002e-04, -6.4314e-05, 3.2832e-06, -9.3915e-08, 1.1328e-09),
    19: (-1.0206, -8.3318e-02, -3.2337e-03, 4.8881e-03, -9.2407e-04, 8.7529e-05, -4.7112e-06, 1.4026e-07, -1.9326e-09, 5.5035e-12),
    20: (-3.379, -4.6484e-02, 7.7058e-03, -6.5505e-04, 3.8006e-05, -4.8001e-06, 6.2193e-07, -4.2392e-08, 1.4077e-09, -1.8304e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-8")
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
