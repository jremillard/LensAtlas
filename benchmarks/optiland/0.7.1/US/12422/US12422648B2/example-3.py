"""US12422648B2/example-3: camera lens, 9 elements, 14.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.09 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.502, 1.5, (1.5168, 64.17)),  # 1
    (9.127, 4.976, None),
    (38.566, 1.705, (1.5365, 55.88)),
    (62.696, 0.15, None),
    (11.589, 2.851, (1.5365, 55.88)),  # 5
    (8.83, 1.809, None),
    (INF, -0.127, None),  # 7: stop
    (31.688, 4.322, (1.768, 49.24)),
    (-18.192, 0.15, None),
    (15.079, 3.7, (1.5365, 55.88)),  # 10
    (-18.654, 0.15, None),
    (-33.137, 1.52, (1.6397, 23.53)),
    (10.919, 1.029, None),
    (23.266, 3.908, (1.5365, 55.88)),
    (-50.0, 1.316, None),  # 15
    (12.549, 2.1, (1.5365, 55.88)),
    (-43.295, 0.91, None),
    (-14.533, 2.0, (1.5365, 55.88)),
    (12.953, 2.0, None),
    (INF, 1.1, (1.5168, 64.17)),  # 20
    (INF, 1.322, None),
    (INF, 1.1, (1.5168, 64.17)),
    (INF, 0.013, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 4.7222e-04, -4.401e-06, -2.8628e-07, 3.7572e-09, 0.0, 0.0),
    4: (0.0, 1.267e-03, -1.389e-05, -7.1737e-07, 1.4234e-08, 0.0, 0.0),
    5: (0.0, 7.1064e-05, 9.7142e-07, -5.2555e-07, 1.3594e-08, 0.0, 0.0),
    6: (0.0, -1.1098e-03, 3.1461e-05, -1.1503e-06, 2.9209e-08, 0.0, 0.0),
    8: (0.0, -1.239e-04, 2.3157e-06, -3.3924e-07, 9.5205e-09, 0.0, 0.0),
    9: (0.0, 9.6096e-05, -8.7548e-06, 1.7625e-07, -1.0549e-09, 0.0, 0.0),
    10: (0.0, 1.464e-05, -9.7359e-06, 1.3783e-07, 9.0921e-10, 0.0, 0.0),
    11: (0.0, -2.4023e-04, -6.6851e-06, 1.2929e-07, 1.5543e-09, 0.0, 0.0),
    12: (0.0, -1.25e-04, -4.374e-06, 2.8848e-08, 1.6346e-09, 0.0, 0.0),
    13: (0.0, -4.0285e-04, 1.7808e-05, -4.7599e-07, 3.223e-09, 0.0, 0.0),
    14: (0.0, -5.3481e-04, 2.0928e-05, -1.7357e-07, -4.0559e-10, -3.0186e-11, 0.0),
    15: (0.0, -1.5987e-03, 6.0673e-05, -1.2039e-06, 1.686e-08, -1.1435e-10, 0.0),
    16: (0.0, -1.3344e-03, 1.4721e-05, -2.9644e-07, 1.1355e-09, 1.3727e-11, 0.0),
    17: (0.0, 1.6494e-03, -5.3255e-05, 7.8367e-07, -6.096e-09, 1.9613e-11, 0.0),
    18: (0.0, 1.0345e-03, -2.6754e-05, 6.7709e-07, -1.0078e-08, 7.8768e-11, -2.5687e-13),
    19: (0.0, -1.0504e-03, 1.4659e-05, -2.4687e-07, 3.0639e-09, -1.8159e-11, 3.1843e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422648B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 19, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[18:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
