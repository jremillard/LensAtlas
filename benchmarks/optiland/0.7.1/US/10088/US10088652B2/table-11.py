"""US10088652B2/table-11: miniature camera lens, 5 elements, 2.37 mm, f/2.155. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 800.0
STOP = 3
EPD = 2.37 / 2.155

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.637, 0.19, (1.547, 56)),  # 1
    (1.124, 0.039, None),
    (1.124, 0.452, (1.547, 56)),  # 3: stop
    (-2.618, 0.028, None),
    (10.356, 0.19, (1.658, 21.5)),  # 5
    (2.232, 0.447, None),
    (-1.33, 0.58, (1.547, 56)),
    (-0.729, 0.029, None),
    (2.165, 0.537, (1.538, 56)),
    (0.736, 0.313, None),  # 10
    (INF, 0.11, (1.519, 64.2)),
    (INF, 0.517, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-13.68, -2.435e-02, 1.34e-01, -1.029e+00, 1.353e+00, -1.775e-01, -9.241e-01, -8.149e-01, -3.007e-01, -1.618e-02),
    2: (-10.44, -4.531e-01, 8.362e-01, -5.434e-01, 1.506e+00, -1.019e+01, 9.338e+00, -3.561e+00, -1.543e-01, 0.0),
    3: (-10.95, -1.491e-01, 2.231e-02, 9.055e-01, 7.624e-01, -1.508e+01, 1.381e+01, -6.427e+00, -1.114e-01, 0.0),
    4: (-49.69, -4.837e-01, 8.958e-01, -3.283e+00, 1.064e+01, -2.483e+01, 2.358e+01, -9.257e+00, 1.151e-01, 0.0),
    6: (-3.545, 1.911e-01, -2.681e-01, 4.608e-02, 6.721e-01, 4.43e-01, -2.708e+00, 1.995e+00, 1.826e-02, 0.0),
    7: (1.678, 1.023e-01, -4.191e-01, 4.541e-01, -3.974e-01, 5.95e-01, -6.053e-01, -2.036e-01, -4.602e-02, 1.726e+00),
    8: (-0.4854, 3.523e-01, -4.394e-01, 5.649e-01, -1.803e-01, -1.067e-01, 7.227e-02, 8.195e-02, 7.719e-02, 8.444e-02),
    9: (-0.1182, -4.438e-01, 3.672e-01, -2.037e-01, 8.109e-02, -2.211e-02, 3.339e-03, -1.242e-04, -1.432e-05, -1.046e-06),
    10: (-4.476, -1.804e-01, 1.325e-01, -7.006e-02, 2.305e-02, -4.406e-03, 4.388e-04, -2.905e-05, 3.689e-06, -2.661e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10088652B2/table-11")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
