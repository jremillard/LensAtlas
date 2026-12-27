"""US9557530B2/embodiment-8: miniature camera lens, 6 elements, 2.6 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.6 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.278, 0.325, (1.542, 62.9)),
    (2.486, 0.03, None),
    (1.226, 0.224, (1.544, 55.9)),
    (1.301, 0.059, None),  # 5
    (1.034, 0.215, (1.544, 55.9)),
    (1.101, 0.132, None),
    (18.825, 0.549, (1.544, 55.9)),
    (-2.09, 0.035, None),
    (94.262, 0.23, (1.639, 23.5)),  # 10
    (3.073, 0.313, None),
    (0.802, 0.58, (1.535, 55.7)),
    (0.805, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.303, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.092125, -8.7015e-02, 2.597e-01, -2.1691e+00, 6.3076e+00, -7.7919e+00, -2.0531e+00, -2.827e-10),
    3: (-15.921, -4.0316e-01, -3.2446e+00, 2.947e+01, -1.5792e+02, 4.8336e+02, -7.8501e+02, 5.2357e+02),
    4: (-4.4744, -1.0543e-02, -2.1262e+00, 8.1507e+00, -3.5238e+01, 7.1704e+01, -5.7444e+01, 1.2688e-09),
    5: (1.5429, -4.1258e-01, 1.1636e+00, -5.5785e+00, 3.3037e+00, 1.2058e+01, -1.7393e+01, -2.512e-03),
    6: (-0.14326, -1.1819e+00, 9.9679e-01, -2.8035e+00, 1.0854e+01, -1.3692e+01, 3.7401e+00, 1.2342e-03),
    7: (-6.6664, 1.2402e-01, -1.872e+00, 4.107e+00, -5.0651e+00, 2.9061e+00, 3.1001e-01, -1.2377e+00),
    8: (-89.878, 3.3552e-01, -7.4483e-01, 4.411e+00, -1.9463e+01, 4.1539e+01, -4.4909e+01, 1.925e+01),
    9: (0.30568, -2.1326e+00, 8.5608e+00, -2.2154e+01, 4.1437e+01, -5.2344e+01, 3.8891e+01, -1.2328e+01),
    10: (-49.922, -3.3535e+00, 1.131e+01, -2.2974e+01, 3.1368e+01, -2.6956e+01, 1.3555e+01, -3.2976e+00),
    11: (-49.943, -2.2011e+00, 7.0466e+00, -1.4676e+01, 2.1058e+01, -1.8113e+01, 8.2118e+00, -1.5083e+00),
    12: (-0.76485, -1.4381e+00, 1.6714e+00, -1.6203e+00, 1.1364e+00, -5.0458e-01, 1.241e-01, -1.3007e-02),
    13: (-2.0303, -5.3834e-01, 5.6636e-01, -4.0734e-01, 1.8937e-01, -5.4509e-02, 8.7792e-03, -6.0129e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-8")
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
