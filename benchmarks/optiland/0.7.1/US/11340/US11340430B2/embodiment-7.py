"""US11340430B2/embodiment-7: wide-angle lens, 9 elements, 1.94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.94 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.253, 0.3, (1.515, 56.4)),  # 1
    (1.585, 0.34, None),
    (1.416, 0.417, (1.603, 28.5)),
    (2.449, 0.428, None),
    (INF, -0.05, None),  # 5: stop
    (4.816, 0.383, (1.561, 44.9)),
    (-16.463, 0.026, None),
    (-34.681, 0.253, (1.705, 14)),
    (-10.642, 0.043, None),
    (-12.975, 0.587, (1.544, 55.9)),  # 10
    (-3.823, 0.029, None),
    (13.918, 0.581, (1.544, 55.9)),
    (-3.442, 0.138, None),
    (-1.019, 0.27, (1.705, 14)),
    (-2.508, 0.025, None),  # 15
    (1.721, 0.55, (1.544, 55.9)),
    (-8.46, 0.025, None),
    (0.961, 0.42, (1.686, 18.4)),
    (0.844, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 4.5384e-02, -1.3036e-02, 2.2684e-03, 5.7127e-05, -9.5168e-05, 1.5751e-05, -8.6958e-07, 0.0, 0.0),
    2: (-1.1771, -7.1232e-02, 5.4256e-02, -3.1587e-02, 1.0229e-02, -1.1484e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-0.13175, -6.168e-02, 4.8706e-02, 3.0972e-02, 3.5091e-02, -4.5936e-02, 0.0, 0.0, 0.0, 0.0),
    4: (1.2504, 1.7384e-01, 1.2218e-01, 1.6907e-01, 1.3801e-01, 1.2989e-01, 0.0, 0.0, 0.0, 0.0),
    6: (10.644, 2.2696e-02, 2.4872e-01, -8.0017e-01, 1.4222e+00, -9.542e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-132.09, -3.7929e-03, -2.5504e-02, -2.1902e-02, -4.65e-02, 1.1864e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -8.0903e-03, -9.9521e-03, -7.3864e-04, 3.7562e-02, 3.1735e-02, 0.0, 0.0, 0.0, 0.0),
    9: (11.011, 5.878e-04, 2.5898e-02, 2.1032e-02, 1.5374e-02, 2.4543e-02, 0.0, 0.0, 0.0, 0.0),
    10: (-90.0, 9.3497e-03, -1.3547e-03, 1.1352e-02, 1.4705e-02, -4.7343e-03, 0.0, 0.0, 0.0, 0.0),
    11: (-83.462, -4.3391e-01, 4.4622e-01, -4.8801e-01, 3.4653e-01, -9.8873e-02, 0.0, 0.0, 0.0, 0.0),
    12: (-90.0, -3.0722e-01, 2.4243e-01, -3.4992e-01, 2.6155e-01, 1.5498e-02, -1.6935e-01, 8.2569e-02, 0.0, 0.0),
    13: (-6.0303, -2.2022e-01, -1.6193e-01, 6.5946e-01, -8.6722e-01, 5.1168e-01, -1.3786e-01, 1.568e-02, 0.0, 0.0),
    14: (-2.4609, -1.0153e-01, -9.1813e-03, 6.2771e-01, -1.0588e+00, 7.0239e-01, -1.9386e-01, 1.5224e-02, 0.0, 0.0),
    15: (0.94936, -2.3031e-01, 4.2617e-01, -2.6914e-01, 6.2959e-02, 1.089e-02, -7.7969e-03, 1.0161e-03, 0.0, 0.0),
    16: (-4.2285, 4.9015e-02, -1.6168e-02, -3.0452e-02, 1.9657e-02, -5.2042e-03, 6.8256e-04, -3.6504e-05, 0.0, 0.0),
    17: (-35.452, 3.9169e-01, -3.2789e-01, 1.3475e-01, -3.1783e-02, 4.2553e-03, -2.9887e-04, 8.5544e-06, 0.0, 0.0),
    18: (-1.4298, -3.0486e-01, 1.9978e-01, -1.308e-01, 7.1937e-02, -2.6665e-02, 6.2276e-03, -8.8334e-04, 6.9623e-05, -2.3386e-06),
    19: (-3.0786, -1.182e-01, 4.0393e-02, -5.1519e-03, -2.9329e-05, -6.9599e-05, 5.4905e-05, -1.044e-05, 8.4381e-07, -2.5619e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-7")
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
