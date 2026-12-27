"""US12782688B2/embodiment-10: wide-angle lens, 8 elements, 6.31 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.31 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.927, 0.7, (1.497, 81.6)),  # 1
    (4.9902, 1.726, None),
    (INF, 0.138, None),
    (45.6898, 2.558, (1.614, 25.7)),
    (-10.6519, -0.069, None),  # 5
    (INF, 1.706, None),  # 6: stop
    (-13.9728, 0.8, (1.808, 22.7)),
    (25.0, 0.201, None),
    (33.2816, 1.909, (1.729, 54.7)),
    (-9.434, -0.876, None),  # 10
    (INF, 0.926, None),
    (10.5045, 2.805, (1.64, 60.2)),
    (-24.0077, 0.174, None),
    (-54.3117, 2.092, (1.544, 55.9)),
    (-11.1111, 0.554, None),  # 15
    (-10.1054, 0.757, (1.656, 21.3)),
    (-116.0921, 3.825, None),
    (4.3908, 1.398, (1.544, 55.9)),
    (5.2741, 1.855, None),
    (INF, 0.9, (1.517, 64.2)),  # 20
    (INF, 0.921, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-74.1771, 2.899e-04, -5.02e-05, 6.423e-06, -3.578e-07, 7.434e-09, 0.0, 0.0),
    2: (0.362481, 2.423e-03, -4.013e-04, 3.921e-05, -1.235e-06, -2.692e-08, 0.0, 0.0),
    4: (-54.2284, -1.031e-03, -3.144e-04, 8.796e-05, -1.89e-05, 2.159e-06, -1.27e-07, 2.445e-09),
    5: (7.72644, 7.812e-04, -1.315e-06, -4.753e-05, 1.27e-05, -1.784e-06, 1.308e-07, -3.788e-09),
    7: (-9.28384, 2.888e-03, -6.695e-04, 7.569e-05, -4.423e-06, 8.71e-08, 0.0, 0.0),
    8: (-56.3204, 3.08e-03, -5.792e-04, 5.527e-05, -2.464e-06, 3.849e-08, 0.0, 0.0),
    9: (-58.8285, 1.144e-03, -6.887e-05, 1.754e-06, 5.26e-08, -2.85e-09, 0.0, 0.0),
    10: (-1.41571, -3.029e-04, 4.235e-05, 4.91e-06, -6.844e-07, 1.926e-08, 0.0, 0.0),
    12: (-0.390819, -6.455e-04, 3.489e-05, 7.822e-08, -1.846e-08, -8.468e-11, 0.0, 0.0),
    13: (1.39956, 1.072e-04, -1.092e-04, 1.169e-05, -4.53e-07, 5.971e-09, 0.0, 0.0),
    14: (-87.8937, 1.707e-04, -1.09e-04, 1.366e-05, -6.432e-07, 9.874e-09, 0.0, 0.0),
    15: (2.36422, -7.542e-05, 4.455e-05, -6.76e-06, 5.524e-07, -2.207e-08, 3.287e-10, 0.0),
    16: (2.17515, -2.333e-03, 6.01e-04, -6.664e-05, 3.773e-06, -1.112e-07, 1.392e-09, 0.0),
    17: (-90.0, -3.529e-03, 6.355e-04, -6.053e-05, 3.157e-06, -8.792e-08, 1.051e-09, 0.0),
    18: (-3.27468, -6.595e-04, 1.95e-05, -3.44e-05, 4.601e-06, -3.05e-07, 1.001e-08, -1.312e-10),
    19: (-4.54733, -2.87e-05, -2.221e-04, 7.685e-06, 4.45e-07, -5.888e-08, 2.247e-09, -2.997e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-10")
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
