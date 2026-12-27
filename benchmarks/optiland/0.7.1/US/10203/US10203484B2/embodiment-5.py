"""US10203484B2/embodiment-5: miniature camera lens, 6 elements, 3.127 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.127 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.52959102, 5.0, (1.642, 47.71)),  # 1
    (3.656930247, 3.206, None),
    (-19.03679349, 4.722, (2.002, 21.75)),
    (-8.777441966, 0.491, None),
    (-6.302756358, 5.0, (1.599, 63.03)),  # 5
    (-6.357767215, 0.573, None),
    (INF, 0.11, None),  # 7: stop
    (6.553909147, 2.213, (1.609, 61.98)),
    (-8.370818948, 0.05, None),
    (-309.8312771, 1.494, (2.003, 19.32)),  # 10
    (5.79800065, 0.361, None),
    (5.438259454, 5.0, (1.626, 58.42)),
    (82.45234349, 0.409, None),
    (INF, 1.0, (1.517, 64.13)),
    (INF, 1.213, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -9.044622e-06, 0.0),
    2: (0.0, 3.330375e-04, 0.0),
    3: (0.05145221, 8.977547e-05, 0.0),
    4: (0.00222199, 8.316463e-04, 0.0),
    5: (0.005078937, 8.913196e-04, 0.0),
    6: (-0.06610452, 8.067903e-04, 0.0),
    8: (-0.09215798, 2.833138e-04, 0.0),
    9: (-0.0001091084, 9.664308e-04, 0.0),
    10: (-71.19537, -1.096479e-04, 0.0),
    11: (-0.01898911, 9.0537e-06, 0.0),
    12: (-0.08950428, 4.303931e-04, -5.396444e-05),
    13: (1.814825, 9.087982e-04, 1.430575e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203484B2/embodiment-5")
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
