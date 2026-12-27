"""US9602731B2/embodiment-4: wide-angle lens, 6 elements, 2.62 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.62 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.926, 0.5, (1.544, 55.9)),  # 1
    (1.947, 1.14, None),
    (-6.517, 1.093, (1.583, 30.2)),
    (-8.796, 0.543, None),
    (INF, -0.121, None),  # 5: stop
    (16.02, 0.847, (1.514, 56.8)),
    (-4.852, 0.181, None),
    (1.804, 1.633, (1.535, 55.7)),
    (-1.794, 0.1, None),
    (-1.66, 0.577, (1.639, 23.5)),  # 10
    (12.719, 0.994, None),
    (4.729, 0.5, (1.535, 55.7)),
    (4.092, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.314, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (31.781, -2.6871e-03, 9.0291e-04, -6.8419e-05, 2.4278e-06, 0.0, 0.0),
    2: (-0.55346, 5.6973e-03, 5.9238e-03, -2.318e-03, 1.0503e-03, 0.0, 0.0),
    3: (15.086, -1.5772e-02, -5.3223e-03, -1.075e-04, 1.2261e-03, 2.2388e-05, 0.0),
    4: (35.181, 6.5484e-02, -1.9592e-02, 1.5949e-04, 5.0469e-03, -6.6122e-04, 0.0),
    6: (-13.375, 1.1936e-01, -5.6605e-02, 1.885e-02, -2.1113e-03, 0.0, 0.0),
    7: (-8.529, -3.483e-02, 2.503e-02, -1.5544e-02, 5.0606e-03, 0.0, 0.0),
    8: (-5.2701, 3.8909e-02, -2.0929e-02, 5.681e-03, -2.1688e-03, 0.0, 0.0),
    9: (-1.0016, 3.9892e-02, 1.8879e-03, -1.4842e-02, 5.8922e-03, -7.1252e-04, 5.8597e-06),
    10: (-2.9048, 2.1157e-02, 6.0705e-03, -2.0013e-02, 1.0509e-02, -1.6234e-03, -8.6733e-07),
    11: (52.777, 6.6896e-02, -1.1638e-02, 1.711e-03, -5.1379e-04, -2.8731e-05, 0.0),
    12: (-3.0592, -9.0033e-03, -2.975e-03, 9.8032e-04, -1.0397e-04, 4.2592e-06, 0.0),
    13: (-0.32861, -1.0548e-02, -4.7423e-03, 1.5248e-03, -2.5153e-04, 2.2032e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9602731B2/embodiment-4")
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
