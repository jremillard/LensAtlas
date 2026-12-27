"""US10139594B2/embodiment-9: miniature camera lens, 4 elements, 8.79 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.79 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.475, None),  # 1: stop
    (2.462, 0.937, (1.515, 56.5)),
    (20.303, 0.302, None),
    (-11.608, 2.246, (1.66, 20.4)),
    (-25.574, 1.111, None),  # 5
    (-32.258, 1.304, (1.66, 20.4)),
    (8.46, 0.409, None),
    (-2.256, 0.489, (1.544, 55.9)),
    (-2.395, 1.337, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.82, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.081992, -4.6898e-03, 8.8565e-03, -1.7589e-02, 1.6552e-02, -8.6189e-03, 2.291e-03, -2.4311e-04),
    3: (90.0, -2.2914e-03, -3.4173e-03, 2.6826e-03, -1.4665e-03, 4.0627e-04, 4.1706e-06, 0.0),
    4: (25.578, 2.8569e-03, 3.2104e-05, 1.1436e-03, -2.9878e-04, 1.3339e-04, 1.0371e-05, 0.0),
    5: (-87.543, 3.8912e-05, 3.4027e-03, 1.2358e-03, -8.6424e-04, 4.4316e-04, 0.0, 0.0),
    6: (-25.339, -5.4143e-02, 5.8134e-03, -6.4431e-03, 2.8719e-03, -6.8638e-04, 1.5741e-04, 0.0),
    7: (15.301, -6.0369e-02, 1.7812e-02, -6.0686e-03, 1.1862e-03, -1.0221e-04, 5.1608e-06, 0.0),
    8: (-1.0934, -7.3738e-03, 4.1809e-02, -1.0889e-02, -1.6114e-03, 1.2653e-03, -2.1452e-04, 1.2082e-05),
    9: (-1.3279, 7.9063e-03, 1.8529e-02, -2.2054e-03, -1.3204e-03, 4.052e-04, -3.8548e-05, 1.0908e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-9")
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
