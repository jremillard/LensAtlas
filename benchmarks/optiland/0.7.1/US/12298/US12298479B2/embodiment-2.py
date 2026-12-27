"""US12298479B2/embodiment-2: wide-angle lens, 6 elements, 1.29 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.29 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.521, 0.324, (1.545, 55.912)),  # 1
    (11.869, 0.267, None),
    (1.472, 0.348, (1.636, 23.785)),
    (1.647, 0.275, None),
    (INF, 0.005, None),  # 5: stop
    (33.033, 0.459, (1.545, 55.912)),
    (-0.889, 0.197, None),
    (-3.079, 0.594, (1.545, 55.912)),
    (-2.727, 0.035, None),
    (-4.4, 0.23, (1.661, 20.412)),  # 10
    (8.395, 0.223, None),
    (0.643, 0.56, (1.535, 55.796)),
    (0.99, 0.353, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-27.391, 5.3204e-01, -1.1511e+00, 1.6884e+00, -1.6985e+00, 1.1863e+00, -5.6523e-01, 1.7473e-01, -3.1459e-02, 2.495e-03),
    2: (57.834, 1.614e+00, -5.2554e+00, 1.1193e+01, -1.681e+01, 2.0852e+01, -2.2086e+01, 1.6721e+01, -7.29e+00, 1.3381e+00),
    3: (0.86657, 5.9762e-01, -4.1736e+00, 3.1928e+01, -1.8846e+02, 8.6618e+02, -2.7262e+03, 5.3956e+03, -6.0246e+03, 2.857e+03),
    4: (8.2283, 7.6536e-01, -5.3146e+00, 1.2569e+02, -1.7161e+03, 1.7539e+04, -1.207e+05, 5.2452e+05, -1.2822e+06, 1.3283e+06),
    6: (-99.0, 1.111e-01, -6.9104e+00, 3.0415e+02, -7.9357e+03, 1.2938e+05, -1.3283e+06, 8.3319e+06, -2.9121e+07, 4.3405e+07),
    7: (0.36815, 2.0811e-01, 2.0873e+00, -6.2291e+01, 8.7391e+02, -7.4778e+03, 3.9515e+04, -1.2652e+05, 2.2572e+05, -1.7228e+05),
    8: (-4.3573, 3.2441e-01, 1.7744e+00, -3.262e+01, 2.6171e+02, -1.2442e+03, 3.6332e+03, -6.4322e+03, 6.3581e+03, -2.6916e+03),
    9: (7.1247, -4.3744e+00, 1.2557e+01, 5.9781e+01, -7.3505e+02, 3.5615e+03, -1.0007e+04, 1.6574e+04, -1.492e+04, 5.6213e+03),
    10: (-4.3332, -5.5731e+00, 1.5981e+01, 8.104e+01, -9.2661e+02, 4.2309e+03, -1.1301e+04, 1.7967e+04, -1.5634e+04, 5.7152e+03),
    11: (49.9, -3.5854e+00, 1.8908e+01, -6.7547e+01, 1.8187e+02, -3.4724e+02, 4.3911e+02, -3.4435e+02, 1.5064e+02, -2.8012e+01),
    12: (-4.9207, -4.7173e-01, 1.0447e+00, -2.6143e+00, 4.5789e+00, -4.948e+00, 3.2406e+00, -1.2519e+00, 2.6245e-01, -2.3036e-02),
    13: (-4.2973, 1.0038e-02, -4.1905e-01, 7.4127e-01, -7.3051e-01, 4.6274e-01, -1.9159e-01, 4.9421e-02, -7.1032e-03, 4.2995e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12298479B2/embodiment-2")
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
