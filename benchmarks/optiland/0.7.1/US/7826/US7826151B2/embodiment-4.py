"""US7826151B2/embodiment-4: miniature camera lens, 5 elements, 3.82 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.82 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (1.6309, 0.577, (1.544, 55.9)),
    (50.0, 0.254, None),
    (-6.2659, 0.567, (1.632, 23.4)),
    (6.3845, 0.595, None),  # 5
    (-2.63676, 0.467, (1.544, 55.9)),
    (-1.53265, 0.07, None),
    (1.81232, 0.526, (1.544, 55.9)),
    (1.70054, 0.2, None),
    (3.9358, 0.456, (1.53, 55.8)),  # 10
    (1.72941, 0.5, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.383732, 6.52406e-03, 1.34131e-03, -1.85615e-02, 1.55808e-02, 0.0),
    3: (-1.0, -1.26393e-03, -1.22843e-01, 1.28473e-01, -1.44427e-01, 0.0),
    4: (20.0, -6.25881e-02, -2.45549e-01, 2.84382e-01, -2.31754e-01, 0.0),
    5: (-2.50576, 3.71554e-02, -2.30113e-01, 2.5806e-01, -1.52593e-01, 4.58557e-02),
    6: (-7.96225, 3.10714e-01, -2.30716e-01, 8.69199e-02, -1.27392e-02, -4.98079e-03),
    7: (-0.866242, 1.94704e-01, 1.73572e-02, -3.61995e-02, 7.2955e-03, 0.0),
    8: (-3.05074, -1.23602e-01, 2.93392e-02, -6.22203e-03, 3.66878e-04, 0.0),
    9: (-2.92204, -8.94261e-02, 2.78585e-02, -1.10412e-02, 2.14494e-03, -1.97091e-04),
    10: (-20.0, -1.51248e-02, 8.56419e-04, 3.34632e-04, 9.81896e-05, -1.71293e-05),
    11: (-7.61011, -4.62221e-02, 5.64118e-03, 6.89247e-04, -1.1928e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7826151B2/embodiment-4")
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
