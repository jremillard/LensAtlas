"""US11598935B2/embodiment-6: wide-angle lens, 9 elements, 4.22 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.22 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (89.182, 0.398, (1.614, 26)),  # 1
    (18.424, 0.03, None),
    (1.758, 0.595, (1.58, 36)),
    (2.294, 0.23, None),
    (INF, 0.048, None),  # 5: stop
    (6.608, 0.266, (1.639, 23.5)),
    (5.877, 0.05, None),
    (2525.715, 0.774, (1.544, 56)),
    (-2.078, 0.03, None),
    (-13.005, 0.285, (1.639, 23.5)),  # 10
    (-6.657, 0.05, None),
    (-9.075, 0.25, (1.686, 18.4)),
    (7.083, 0.716, None),
    (-3.463, 0.355, (1.705, 14)),
    (-3.491, 0.064, None),  # 15
    (-3.34, 0.898, (1.58, 36)),
    (-0.935, 0.035, None),
    (5.051, 0.55, (1.65, 21.4)),
    (0.953, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (90.0, 5.6584e-02, -2.5495e-02, 1.8053e-02, -9.1285e-03, 3.0526e-03, -5.2061e-04, -5.0181e-06, 1.6244e-05, -1.763e-06),
    2: (66.782, 5.5201e-02, -2.4475e-02, 3.7409e-02, -3.9424e-02, 2.8975e-02, -1.3636e-02, 3.7971e-03, -5.6394e-04, 3.313e-05),
    3: (0.14078, -2.9145e-02, 1.2346e-02, -1.7849e-03, -4.0358e-03, 4.7313e-03, -2.1768e-03, 0.0, 0.0, 0.0),
    4: (-4.1517, 1.5285e-02, 6.3313e-03, -3.7591e-02, 2.022e-01, -5.5571e-01, 8.877e-01, -8.348e-01, 4.2217e-01, -8.8922e-02),
    6: (0.0, -5.5249e-02, -1.844e-02, -2.4781e-02, 3.1896e-02, -2.1131e-02, 1.7255e-03, 0.0, 0.0, 0.0),
    7: (0.0, -2.5084e-02, -1.0181e-02, -1.6287e-02, 1.6723e-02, -6.8401e-03, 2.2199e-03, 0.0, 0.0, 0.0),
    8: (0.0, 5.3439e-03, 1.9341e-02, -1.4584e-02, -9.9546e-03, 2.1225e-02, -6.6916e-03, 0.0, 0.0, 0.0),
    9: (-7.445, -1.9455e-01, 2.0724e-01, -1.5153e-01, -4.707e-03, 8.3255e-02, -5.253e-02, 1.1685e-02, 0.0, 0.0),
    10: (80.358, -6.69e-02, -4.8597e-02, 1.6263e-01, -2.5622e-01, 1.6861e-01, -5.9097e-02, 1.0278e-02, 0.0, 0.0),
    11: (18.848, 2.1148e-01, -5.8975e-01, 6.8793e-01, -5.3123e-01, 2.6047e-01, -7.343e-02, 9.3016e-03, 0.0, 0.0),
    12: (22.122, 1.0734e-01, -3.0807e-01, 2.3886e-01, -6.329e-02, -7.5741e-03, 6.9453e-03, -9.6009e-04, 0.0, 0.0),
    13: (7.7763, -8.4218e-02, 6.3528e-02, -8.9465e-02, 1.0338e-01, -7.25e-02, 3.0086e-02, -7.2687e-03, 9.2779e-04, -4.6078e-05),
    14: (-4.5605, -2.0209e-02, -1.1136e-02, -3.6944e-02, 6.6978e-02, -4.9801e-02, 1.9802e-02, -4.1385e-03, 3.5576e-04, 0.0),
    15: (0.0, -9.6622e-02, 1.5271e-01, -1.6491e-01, 1.0915e-01, -4.7991e-02, 1.4052e-02, -2.5659e-03, 2.6007e-04, -1.1084e-05),
    16: (0.042734, -1.9661e-01, 2.7462e-01, -2.0765e-01, 9.5309e-02, -2.7434e-02, 5.0471e-03, -5.8104e-04, 3.8329e-05, -1.1093e-06),
    17: (-3.9243, -1.223e-01, 7.669e-02, -3.388e-02, 1.1413e-02, -2.4992e-03, 3.3641e-04, -2.6785e-05, 1.1543e-06, -2.0835e-08),
    18: (-3.0461, -5.1565e-02, 1.2355e-02, -2.5642e-03, 4.0015e-04, -4.0966e-05, 2.6566e-06, -1.0556e-07, 2.3536e-09, -2.2608e-11),
    19: (-5.0284, -3.0297e-02, 7.8204e-03, -1.5936e-03, 2.2957e-04, -2.3216e-05, 1.5689e-06, -6.6275e-08, 1.5706e-09, -1.5869e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-6")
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
