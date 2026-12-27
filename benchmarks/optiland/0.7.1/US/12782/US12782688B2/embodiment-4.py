"""US12782688B2/embodiment-4: wide-angle lens, 10 elements, 5.79 mm, f/1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 5.79 / 1.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.9795, 3.1, (1.697, 56.2)),  # 1
    (4.915, 1.818, None),
    (INF, 0.114, None),
    (76.9231, 2.996, (1.697, 16.3)),
    (-49.4969, -0.081, None),  # 5
    (INF, 0.474, None),  # 6: stop
    (-9.8254, 3.193, (1.847, 23.8)),
    (-63.5194, 0.005, (1.55, 43.9)),
    (-63.5194, 1.529, (1.804, 46.6)),
    (-11.9584, -0.784, None),  # 10
    (INF, 0.834, None),
    (12.1808, 3.524, (1.804, 46.6)),
    (-21.2946, 1.028, None),
    (24.2363, 4.438, (1.544, 56)),
    (-8.9099, 0.03, (1.485, 53.2)),  # 15
    (-8.9099, 0.798, (1.697, 16.3)),
    (47.3018, 1.001, None),
    (18.9164, 1.738, (1.639, 23.5)),
    (-66.6667, 1.0, None),
    (INF, 0.9, (1.517, 64.2)),  # 20
    (INF, 4.158, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (94.0, -1.209e-03, 1.346e-04, -6.569e-05, 1.396e-05, -1.566e-06, 8.459e-08, -1.635e-09),
    5: (-42.2203, -1.274e-03, 3.623e-04, -1.388e-04, 2.756e-05, -2.858e-06, 1.382e-07, -2.046e-09),
    14: (12.8198, -4.975e-04, 3.86e-06, -6.471e-07, 2.264e-08, -4.221e-10, 0.0, 0.0),
    15: (-0.123722, 6.548e-04, -2.161e-04, 1.724e-05, -7.494e-07, 1.601e-08, -1.139e-10, 0.0),
    16: (-0.123722, 6.548e-04, -2.161e-04, 1.724e-05, -7.494e-07, 1.601e-08, -1.139e-10, 0.0),
    17: (-91.0, -1.412e-03, 1.948e-06, 1.995e-07, 2.038e-08, -2.019e-09, 4.14e-11, 0.0),
    18: (-46.6731, -2.367e-03, -6.037e-05, 2.496e-07, 6.202e-08, 4.543e-10, -1.255e-11, -3.683e-13),
    19: (47.664, -1.269e-03, -4.2e-05, 2.076e-06, -1.23e-08, -7.995e-10, 4.271e-11, -6.367e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 5: 9, 6: 12, 7: 14, 9: 16, 10: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-4")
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
