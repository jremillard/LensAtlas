"""US8274593B2/embodiment-1: miniature camera lens, 4 elements, 3.02 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.02 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.613, 1.681, (1.633, 23.4)),  # 1
    (1.80897, 0.565, None),
    (5.2503, 0.481, (1.544, 55.9)),
    (-4.3009, -0.08, None),
    (INF, 1.016, None),  # 5: stop
    (5.9714, 1.442, (1.544, 55.9)),
    (-1.1451, 0.07, None),
    (6.2637, 0.789, (1.633, 23.4)),
    (1.13536, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.76838, 1.51898e-02, 5.53584e-04, -1.12401e-04, 3.67082e-05, 6.97925e-07, 0.0),
    2: (0.208872, 7.93221e-02, 5.97215e-02, -5.46253e-02, 9.56046e-02, -2.95433e-03, 0.0),
    3: (-6.90403, -1.75207e-02, -7.80536e-02, 1.13287e-01, -1.52277e-01, 0.0, 0.0),
    4: (-5.76824, -8.01426e-02, -8.95492e-03, -5.72068e-02, -3.49583e-03, 0.0, 0.0),
    6: (-1.0, 8.50819e-03, -2.03305e-02, 7.1797e-03, -1.23253e-03, -1.60548e-04, 3.72855e-05),
    7: (-1.23459, 9.38324e-02, -7.26449e-02, 3.58678e-02, -1.08802e-02, 1.5003e-03, 0.0),
    8: (0.0, -1.2898e-01, 4.00835e-02, -1.71595e-02, 5.65423e-03, -7.01499e-04, 2.89973e-06),
    9: (-5.27192, -7.34751e-02, 2.53783e-02, -7.76618e-03, 1.46486e-03, -1.3026e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8274593B2/embodiment-1")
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
