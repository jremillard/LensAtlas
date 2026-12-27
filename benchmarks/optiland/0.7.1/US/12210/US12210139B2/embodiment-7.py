"""US12210139B2/embodiment-7: wide-angle lens, 10 elements, 6.51 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.51 / 1.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.5078, 0.7, (1.693, 53.2)),  # 1
    (6.2192, 1.273, None),
    (20.1069, 2.617, (1.923, 18.9)),
    (17.0885, 0.231, None),
    (INF, 0.351, None),  # 5: stop
    (-14.09, 1.691, (1.702, 41.1)),
    (43.1611, 0.005, (1.514, 38.8)),
    (43.1611, 2.285, (1.772, 49.6)),
    (-10.0657, 0.821, None),
    (INF, -0.721, None),  # 10
    (17.1449, 4.57, (1.697, 55.5)),
    (-7.6073, 0.1, None),
    (37.772, 4.43, (1.729, 54.7)),
    (-7.5545, 0.005, (1.514, 38.8)),
    (-7.5545, 0.7, (1.755, 27.5)),  # 15
    (8.8614, 2.187, None),
    (9.9513, 3.629, (1.729, 54.7)),
    (24.9641, 1.5, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 0.722, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (13.3586, 3.01357e-03, -2.70247e-04, 1.43866e-05, -4.18729e-07, 5.09436e-09),
    2: (-0.326032, 4.57977e-03, -9.54917e-05, -1.161e-05, 2.14976e-06, -5.67885e-08),
    11: (4.59558, -3.39455e-04, 9.40572e-07, -8.05622e-08, 2.02512e-09, -2.41843e-11),
    12: (-0.13339, 2.49727e-04, 5.21954e-08, 1.2262e-07, -3.44513e-09, 6.07674e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-7")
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
