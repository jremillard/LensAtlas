"""US11215798B2/embodiment-9: miniature camera lens, 6 elements, 3.61 mm, f/2.31. Optiland 0.7.1.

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
EPD = 3.61 / 2.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.152, 0.914, (1.545, 55.9)),
    (-3.905, 0.019, None),
    (INF, 0.011, None),
    (-42.595, 0.2, (1.669, 19.5)),  # 5
    (3.784, 0.234, None),
    (2.937, 0.255, (1.587, 28.3)),
    (2.73, 0.366, None),
    (-4.935, 0.321, (1.587, 28.3)),
    (-5.476, 0.077, None),  # 10
    (1.48, 0.376, (1.544, 56)),
    (2.946, 0.511, None),
    (4.296, 0.319, (1.534, 55.9)),
    (1.277, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.0822, 4.2379e-02, 1.6221e-01, -1.3804e+00, 4.3719e+00, -7.7132e+00, 7.1408e+00, -2.7206e+00, 0.0, 0.0),
    3: (-95.221, 1.4055e-01, -1.4389e+00, 2.5674e+00, -9.0083e-01, -2.4296e+00, 2.8798e+00, -9.3858e-01, 0.0, 0.0),
    5: (-87.18, 4.7771e-01, -1.785e+00, 2.7828e+00, -1.4939e+00, -3.9518e-01, 4.7969e-01, 0.0, 0.0, 0.0),
    6: (-27.261, 1.8292e-01, -4.3279e-02, -8.5678e-01, 1.953e+00, -1.6782e+00, 5.0489e-01, 0.0, 0.0, 0.0),
    7: (0.18646, -3.2132e-01, 2.5906e-01, -1.3373e-01, 3.0948e-01, -1.2328e+00, 1.6131e+00, -6.5658e-01, 0.0, 0.0),
    8: (-6.9897, -2.0633e-01, 2.7187e-02, -4.4755e-02, 4.3468e-01, -9.3693e-01, 7.8127e-01, -2.0524e-01, 0.0, 0.0),
    9: (8.6353, 3.5477e-01, -3.7288e-01, -4.0136e-01, 1.4491e+00, -1.6882e+00, 8.5675e-01, -1.561e-01, 0.0, 0.0),
    10: (7.3813, 2.2456e-01, -4.2423e-01, 2.8418e-01, 1.7858e-01, -4.9752e-01, 3.5865e-01, -1.1023e-01, 1.2349e-02, 0.0),
    11: (-0.42135, -4.0434e-02, -4.5871e-01, 6.3433e-01, -5.2801e-01, 3.0855e-01, -1.3663e-01, 4.2701e-02, -7.8057e-03, 6.0057e-04),
    12: (-24.023, 2.2008e-01, -5.9557e-01, 6.2324e-01, -3.659e-01, 1.3304e-01, -3.0872e-02, 4.4545e-03, -3.6171e-04, 1.2461e-05),
    13: (0.76475, -3.9677e-01, 1.9919e-03, 2.7045e-01, -1.9815e-01, 6.964e-02, -1.4045e-02, 1.6606e-03, -1.0716e-04, 2.912e-06),
    14: (-1.3857, -4.722e-01, 3.2706e-01, -1.441e-01, 4.4384e-02, -1.0133e-02, 1.6859e-03, -1.8903e-04, 1.2486e-05, -3.6169e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-9")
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
