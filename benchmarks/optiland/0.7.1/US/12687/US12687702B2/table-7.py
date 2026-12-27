"""US12687702B2/table-7: miniature camera lens, 7 elements, 2.85 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -14.317, None),  # 1: stop
    (14.557, 2.0, (2.0221, 29.06)),
    (4.834, 1.967, None),
    (171.804, 1.038, (1.5365, 55.98)),
    (4.757, 2.128, None),  # 5
    (-20.027, 5.393, (1.6604, 20.53)),
    (-7.43, 1.495, None),
    (10.747, 1.84, (1.497, 81.59)),
    (-5.966, 0.38, None),
    (19.352, 2.583, (1.5365, 55.98)),  # 10
    (-10.752, 0.0, None),
    (-10.752, 0.957, (1.6604, 20.53)),
    (3.984, 0.406, None),
    (4.069, 3.86, (1.5365, 55.98)),
    (-11.375, 0.124, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 2.589, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-2693.3, 4.9673e-03, -7.9358e-04, 1.137e-04, -1.2654e-05, 9.7904e-07, -5.0307e-08, 1.6464e-09, -3.1145e-11, 2.5946e-13),
    5: (0.33056, 5.5759e-03, 2.182e-04, -6.7956e-04, 3.3141e-04, -8.739e-05, 1.3823e-05, -1.3132e-06, 6.9259e-08, -1.5567e-09),
    6: (30.698, -1.5349e-03, -5.597e-04, 2.8044e-04, -9.3241e-05, 1.8456e-05, -2.2241e-06, 1.5605e-07, -5.4725e-09, 6.0582e-11),
    7: (-13.775, -4.6554e-03, 3.5219e-04, 3.1243e-05, -3.4931e-05, 1.2539e-05, -2.5455e-06, 3.0136e-07, -1.9317e-08, 5.1655e-10),
    10: (-91.862, -1.3818e-03, 3.2207e-04, -4.0884e-04, 2.1749e-04, -6.7563e-05, 1.2812e-05, -1.4634e-06, 9.2542e-08, -2.4885e-09),
    11: (-0.10537, -1.6929e-02, 4.4523e-03, -4.5803e-04, -1.986e-04, 9.0115e-05, -1.7217e-05, 1.8119e-06, -1.0231e-07, 2.435e-09),
    12: (-0.10537, -1.6929e-02, 4.4523e-03, -4.5803e-04, -1.986e-04, 9.0115e-05, -1.7217e-05, 1.8119e-06, -1.0231e-07, 2.435e-09),
    13: (-5.3038, -4.9995e-03, 2.148e-03, -5.9008e-04, 1.0581e-04, -1.3024e-05, 1.0672e-06, -5.5161e-08, 1.6208e-09, -2.0623e-11),
    14: (-3.0012, -4.3244e-03, 1.2938e-03, -2.3684e-04, 3.3304e-05, -3.4464e-06, 2.4781e-07, -1.1716e-08, 3.2644e-10, -4.0526e-12),
    15: (-99.63, -6.0429e-03, 1.6143e-03, -2.991e-04, 4.2325e-05, -4.1092e-06, 2.6769e-07, -1.1207e-08, 2.6959e-10, -2.7937e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687702B2/table-7")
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
