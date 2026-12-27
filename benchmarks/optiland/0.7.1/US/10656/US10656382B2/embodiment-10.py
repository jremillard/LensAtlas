"""US10656382B2/embodiment-10: wide-angle lens, 5 elements, 2.82 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.82 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.105, 0.371, (1.514, 56.8)),  # 1
    (4.732, 0.961, None),
    (INF, -0.064, None),  # 3: stop
    (3.686, 1.259, (1.544, 56)),
    (-1.52, 0.03, None),  # 5
    (2.635, 0.25, (1.639, 23.5)),
    (1.382, 0.529, None),
    (-4.734, 1.469, (1.544, 56)),
    (-1.039, 0.06, None),
    (2.805, 0.571, (1.639, 23.5)),  # 10
    (0.932, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.661, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.7636e-01, -1.1363e-01, 6.3921e-02, -2.4325e-02, 4.8655e-03, -3.9442e-04, 0.0),
    2: (-20.928, 2.7826e-01, -1.4107e-01, 1.0537e-01, -2.603e-02, -4.4142e-03, 0.0, 0.0),
    4: (0.45068, 5.9835e-03, -3.8477e-02, 4.4414e-02, -6.0448e-02, 0.0, 0.0, 0.0),
    5: (-5.0755, -8.8476e-02, 5.4768e-03, -1.5283e-03, -3.1948e-03, -6.1503e-03, 0.0, 0.0),
    6: (-20.501, -1.0625e-01, 2.4549e-02, -9.1951e-03, -5.6352e-03, -3.9355e-04, 0.0, 0.0),
    7: (-6.3779, -5.7853e-02, 4.5602e-02, -2.7519e-02, 9.174e-03, -1.2908e-03, 0.0, 0.0),
    8: (-87.039, -1.9317e-02, 4.3063e-02, -3.205e-02, 1.4488e-02, -3.3206e-03, 2.6522e-04, 0.0),
    9: (-2.3585, 2.7674e-02, -5.1939e-02, 1.8852e-02, 6.0939e-03, -7.4859e-03, 2.3498e-03, -2.4506e-04),
    10: (-41.053, -3.2548e-02, -3.9789e-02, 2.3636e-02, -5.557e-03, -4.1022e-04, 3.6907e-04, -3.8896e-05),
    11: (-5.1547, -6.2361e-02, 1.8414e-02, -4.1885e-03, 5.7681e-04, -4.6431e-05, 1.8024e-06, -1.3664e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656382B2/embodiment-10")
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
