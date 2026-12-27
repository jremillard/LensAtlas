"""US10310227B2/embodiment-10: miniature camera lens, 7 elements, 4.15 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 1.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.572, None),  # 1: stop
    (1.872, 0.618, (1.545, 56.1)),
    (5.434, 0.03, None),
    (2.145, 0.23, (1.639, 23.5)),
    (1.398, 0.177, None),  # 5
    (2.898, 0.617, (1.544, 56)),
    (-33.635, 0.027, None),
    (INF, 0.345, None),
    (-149.822, 0.28, (1.66, 20.4)),
    (88.767, 0.184, None),  # 10
    (-2.416, 0.35, (1.639, 23.5)),
    (-3.223, 0.046, None),
    (1.775, 0.32, (1.544, 56)),
    (2.59, 0.46, None),
    (2.809, 0.32, (1.544, 56)),  # 15
    (1.408, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.488, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.000000000000000039699, 3.2023e-03, -5.8603e-03, 9.9123e-03, -1.4182e-02, 8.7406e-03, -2.1594e-03, 0.0, 0.0, 0.0),
    3: (-1.0, 1.087e-02, 1.3768e-02, -3.8938e-02, 4.6011e-02, -2.1121e-02, 3.0071e-03, 0.0, 0.0, 0.0),
    4: (-1.1221, -9.6081e-02, 2.9833e-02, -2.6583e-03, 1.4324e-02, -1.2738e-02, 2.8778e-03, 0.0, 0.0, 0.0),
    5: (-0.79815, -1.0433e-01, 2.7343e-02, 3.556e-02, -3.2237e-02, 7.2837e-03, -3.7778e-04, 0.0, 0.0, 0.0),
    6: (-32.291, 1.6101e-01, -1.8095e-01, 1.901e-01, -1.2024e-01, 4.186e-02, -5.7201e-03, 0.0, 0.0, 0.0),
    7: (-1.0, -3.3463e-02, -7.0869e-03, 1.34e-02, -1.1376e-02, 5.3028e-03, -2.4906e-04, 0.0, 0.0, 0.0),
    9: (-1.0, -1.3684e-01, -1.9627e-02, -5.0533e-02, 1.2639e-01, -8.4128e-02, 1.6556e-02, 0.0, 0.0, 0.0),
    10: (0.00000000033068, -6.601e-02, -6.5929e-02, 3.8348e-03, 2.3859e-02, -1.4997e-02, 2.7126e-03, 0.0, 0.0, 0.0),
    11: (-10.342, 1.3547e-01, -3.2418e-01, 6.8507e-01, -1.1145e+00, 1.1103e+00, -6.8393e-01, 2.4355e-01, -4.4862e-02, 3.2762e-03),
    12: (-63.993, -2.2973e-01, 3.7105e-01, -3.8078e-01, 3.2452e-01, -2.236e-01, 1.0184e-01, -2.6846e-02, 3.6486e-03, -1.9625e-04),
    13: (-3.8685, -1.2403e-01, 5.935e-02, -8.2861e-02, 6.0664e-02, -2.361e-02, 4.2513e-03, -1.6125e-04, -3.998e-05, 3.4595e-06),
    14: (-3.1193, 3.0041e-02, -1.2412e-01, 9.0547e-02, -3.9182e-02, 1.1073e-02, -2.0419e-03, 2.3056e-04, -1.4166e-05, 3.5695e-07),
    15: (-22.279, -3.1421e-01, 2.4494e-01, -1.3944e-01, 5.9963e-02, -1.7983e-02, 3.4995e-03, -4.1314e-04, 2.6617e-05, -7.1395e-07),
    16: (-7.6328, -1.9036e-01, 1.3186e-01, -7.0957e-02, 2.6103e-02, -6.4425e-03, 1.0284e-03, -1.0085e-04, 5.5541e-06, -1.3328e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-10")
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
