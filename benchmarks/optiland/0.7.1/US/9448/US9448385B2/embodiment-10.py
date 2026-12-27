"""US9448385B2/embodiment-10: miniature camera lens, 6 elements, 3.94 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (1.566, 0.603, (1.544, 55.9)),
    (-23.142, 0.05, None),
    (-4.628, 0.24, (1.64, 23.3)),
    (31.447, 0.348, None),  # 5
    (66.021, 0.377, (1.64, 23.3)),
    (36.242, 0.29, None),
    (-1.853, 0.513, (1.544, 55.9)),
    (-1.249, 0.089, None),
    (2.749, 0.32, (1.64, 23.3)),  # 10
    (1.988, 0.361, None),
    (2.268, 0.38, (1.535, 55.7)),
    (1.253, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.608, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15259, -1.9383e-02, 7.1882e-02, -2.618e-01, 3.3773e-01, -1.9383e-01, 0.0, 0.0),
    3: (-70.0, -6.4641e-02, -1.2497e-01, 6.7565e-01, -1.1061e+00, 8.0537e-01, -2.3117e-01, 0.0),
    4: (-39.805, -6.3114e-02, -8.3987e-03, 7.4955e-01, -1.5074e+00, 1.2895e+00, -3.8168e-01, 0.0),
    5: (-8.7683, -1.0895e-02, 6.227e-02, 1.9392e-01, -5.198e-01, 3.4634e-01, 1.6287e-02, 0.0),
    6: (-50.0, -2.6624e-01, 4.7227e-01, -2.5723e+00, 6.8765e+00, -1.0396e+01, 8.2775e+00, -2.6001e+00),
    7: (-43.576, -1.451e-01, 2.2437e-01, -8.705e-01, 1.6778e+00, -1.8258e+00, 1.0632e+00, -2.3834e-01),
    8: (-6.0522, 5.762e-03, 8.5144e-02, -1.0764e-01, 4.6849e-02, -5.7296e-03, 0.0, 0.0),
    9: (-1.4965, 2.9591e-02, -5.3307e-03, 5.124e-03, 5.5027e-02, -5.5038e-02, 1.8994e-02, -2.3318e-03),
    10: (-9.7604, -1.1843e-01, 3.7823e-02, -3.1114e-02, 8.2675e-03, -5.9937e-04, 0.0, 0.0),
    11: (-15.705, -7.2056e-02, -5.0018e-04, 9.6109e-03, -1.0052e-02, 4.5596e-03, -8.7238e-04, 5.857e-05),
    12: (-40.875, -2.8788e-01, 1.6525e-01, -5.7811e-02, 1.5191e-02, -2.7787e-03, 2.9782e-04, -1.3839e-05),
    13: (-9.6655, -1.6534e-01, 9.4567e-02, -4.0919e-02, 1.2563e-02, -2.4633e-03, 2.6702e-04, -1.2022e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-10")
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
