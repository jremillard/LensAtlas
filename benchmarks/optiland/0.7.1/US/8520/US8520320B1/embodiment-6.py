"""US8520320B1/embodiment-6: miniature camera lens, 6 elements, 5.15 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.15 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.8303, 1.185, (1.544, 55.9)),  # 1
    (43.4783, 0.1, None),
    (1.45546, 0.31, (1.607, 26.6)),
    (0.89787, 0.546, None),
    (INF, 0.03, None),  # 5: stop
    (3.3814, 1.029, (1.544, 55.9)),
    (-2.00201, 0.394, None),
    (4.172, 0.357, (1.634, 23.8)),
    (2.53916, 0.303, None),
    (-83.3333, 0.568, (1.544, 55.9)),  # 10
    (18.8679, 0.582, None),
    (-1.7247, 0.801, (1.53, 55.8)),
    (-3.9494, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.21, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.04718, -2.17012e-02, -4.41988e-03, -2.38211e-05, 3.06559e-04, -2.15113e-05, -2.1043e-06, 0.0),
    2: (-50.0, -4.45617e-02, 7.89316e-03, -5.23895e-04, 9.02895e-06, 0.0, 0.0, 0.0),
    3: (-0.1817, -7.98794e-02, -5.574e-03, 9.20063e-03, -4.49552e-03, 0.0, 0.0, 0.0),
    4: (-0.0862386, -1.45956e-01, -5.57595e-02, -1.12545e-02, -1.66448e-02, 0.0, 0.0, 0.0),
    6: (5.14144, -3.56516e-02, -6.1344e-02, 1.58454e-01, -2.74934e-01, 1.69417e-01, 0.0, 0.0),
    7: (-0.0517013, -1.475e-01, 7.26353e-02, -5.95215e-02, 1.35776e-02, 0.0, 0.0, 0.0),
    8: (3.0022, -2.8734e-01, 5.04236e-02, -6.1423e-02, 8.55692e-02, -7.14523e-02, 2.58273e-02, 0.0),
    9: (0.440286, -1.71335e-01, 1.63639e-02, 3.56915e-02, -3.14071e-02, 1.41808e-02, -2.42668e-03, 0.0),
    10: (50.0, -3.35086e-02, -1.38308e-02, 6.5459e-03, 2.48983e-03, 9.85721e-04, -1.0295e-03, 1.55565e-04),
    11: (-50.0, -2.63165e-02, -1.84343e-02, 7.61041e-03, -1.01003e-03, 0.0, 0.0, 0.0),
    12: (-0.388369, 9.24109e-02, -2.14115e-02, 4.6412e-03, -2.00729e-04, -2.26665e-05, 0.0, 0.0),
    13: (-9.48854, -1.17215e-01, 2.18395e-02, 2.89703e-03, -1.95947e-03, 3.95522e-04, -2.78993e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520320B1/embodiment-6")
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
