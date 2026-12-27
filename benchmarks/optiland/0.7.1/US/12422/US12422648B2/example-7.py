"""US12422648B2/example-7: camera lens, 9 elements, 14.05 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.042, 1.5, (1.5286, 76.97)),  # 1
    (8.997, 5.112, None),
    (60.213, 1.65, (1.5365, 55.91)),
    (49.5, 0.17, None),
    (10.775, 2.605, (1.6142, 25.6)),  # 5
    (8.464, 1.884, None),
    (INF, -0.247, None),  # 7: stop
    (33.278, 3.997, (1.755, 52.3)),
    (-19.393, 0.15, None),
    (13.017, 3.832, (1.5345, 55.7)),  # 10
    (-23.15, 0.15, None),
    (-150.0, 1.294, (1.6397, 23.53)),
    (11.347, 1.293, None),
    (37.426, 4.2, (1.5443, 55.9)),
    (-15.738, 1.643, None),  # 15
    (17.949, 2.1, (1.5365, 55.91)),
    (9.389, 0.727, None),
    (17.323, 2.0, (1.5365, 55.91)),
    (11.056, 1.0, None),
    (INF, 1.1, (1.5168, 64.17)),  # 20
    (INF, 2.232, None),
    (INF, 1.1, (1.5168, 64.17)),
    (INF, 0.015, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 6.8189e-04, -1.8886e-05, 5.9294e-08, 1.3735e-09, 0.0, 0.0),
    4: (0.0, 1.1406e-03, -2.4854e-05, -4.1073e-07, 1.5399e-08, 0.0, 0.0),
    5: (0.0, -5.349e-04, 8.2716e-06, -5.8905e-07, 1.5206e-08, 0.0, 0.0),
    6: (0.0, -1.3153e-03, 3.1957e-05, -8.1266e-07, 1.475e-08, 0.0, 0.0),
    10: (0.0, -2.466e-04, -4.5552e-06, -7.7364e-09, 1.4599e-09, 0.0, 0.0),
    11: (0.0, -9.1466e-04, 2.9061e-05, -6.632e-07, 5.7966e-09, 0.0, 0.0),
    12: (0.0, -7.5196e-04, 4.2724e-05, -1.0155e-06, 7.0893e-09, 0.0, 0.0),
    13: (0.0, -4.2305e-04, 2.1628e-05, -3.1645e-07, -1.5741e-09, 0.0, 0.0),
    14: (0.0, -2.8195e-04, 1.357e-06, 3.8363e-07, 1.3415e-10, -1.35e-10, 0.0),
    15: (0.0, -4.1374e-04, 1.8509e-05, -3.2555e-07, 8.9512e-09, -9.72e-11, 0.0),
    16: (0.0, -1.6717e-03, 1.6434e-05, 1.3941e-07, -8.971e-09, 8.82e-11, 0.0),
    17: (0.0, -1.8312e-03, 1.7326e-05, -1.144e-07, 3.3047e-10, -1.93e-12, 0.0),
    18: (0.0, -1.9581e-03, 3.9367e-05, -3.0992e-07, 3.6616e-10, 7.34e-12, -3.16e-14),
    19: (0.0, -1.9962e-03, 4.4071e-05, -6.4562e-07, 5.6467e-09, -2.68e-11, 4.36e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422648B2/example-7")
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
