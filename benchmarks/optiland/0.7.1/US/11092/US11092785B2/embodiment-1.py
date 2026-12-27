"""US11092785B2/embodiment-1: miniature camera lens, 5 elements, 3.78 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.78 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.334, None),  # 1: stop
    (1.34, 0.614, (1.545, 56.1)),
    (6.268, 0.12, None),
    (-196.464, 0.204, (1.679, 18.4)),
    (5.738, 0.157, None),  # 5
    (INF, 0.149, None),
    (-167.224, 0.352, (1.582, 30.2)),
    (191.205, 0.427, None),
    (4.512, 0.369, (1.582, 30.2)),
    (12.119, 0.377, None),  # 10
    (3.41, 0.662, (1.534, 55.9)),
    (1.489, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.362, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.13988, -2.9077e-02, 8.3565e-02, -3.5761e-01, 6.4464e-01, -7.1245e-01, 3.7765e-01, -1.0206e-01, 0.0, 0.0),
    3: (17.949, -1.0958e-01, -2.1733e-02, 3.0522e-01, -8.2937e-01, 1.0199e+00, -6.7681e-01, 1.8393e-01, 0.0, 0.0),
    4: (-99.0, -1.1837e-01, 4.7618e-01, -6.9703e-01, 1.4291e+00, -2.482e+00, 2.4631e+00, -9.7355e-01, 0.0, 0.0),
    5: (-22.521, -2.5667e-02, 3.9412e-01, -1.059e-01, 1.2626e-01, -1.138e+00, 2.4809e+00, -1.3312e+00, 0.0, 0.0),
    7: (99.0, -2.8945e-01, 1.2388e-01, 3.1464e-01, -2.5726e+00, 6.6606e+00, -8.0519e+00, 3.9794e+00, 0.0, 0.0),
    8: (99.0, -2.9003e-01, 3.9331e-01, -1.8587e+00, 6.3382e+00, -1.4016e+01, 1.9751e+01, -1.7002e+01, 8.17e+00, -1.6716e+00),
    9: (-22.087, -7.7667e-02, 9.1403e-02, -3.6326e-01, 3.9796e-01, -2.0185e-01, -4.8727e-02, 1.1361e-01, -4.7906e-02, 6.5132e-03),
    10: (-94.784, -1.4336e-01, 3.0092e-01, -5.5556e-01, 5.8792e-01, -4.1929e-01, 2.0098e-01, -5.9672e-02, 9.7184e-03, -6.5945e-04),
    11: (-1.7046, -4.0706e-01, 2.7808e-01, -1.5135e-01, 7.1785e-02, -2.4338e-02, 5.3122e-03, -7.0655e-04, 5.2196e-05, -1.6454e-06),
    12: (-1.0421, -3.2854e-01, 2.2151e-01, -1.2256e-01, 4.7556e-02, -1.2193e-02, 1.9858e-03, -1.9506e-04, 1.0454e-05, -2.3352e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-1")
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
