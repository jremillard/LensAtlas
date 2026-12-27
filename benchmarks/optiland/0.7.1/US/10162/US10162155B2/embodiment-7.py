"""US10162155B2/embodiment-7: miniature camera lens, 5 elements, 3.009 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.009 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.69533306, 0.712, (1.642, 22.46)),  # 1
    (100.0, 0.578, None),
    (INF, 0.1, None),  # 3: stop
    (25.68121481, 0.791, (1.545, 55.96)),
    (-5.08716211, 0.1, None),  # 5
    (-17.02538193, 0.35, (1.642, 22.46)),
    (-20.0426352, 0.326, None),
    (-2.848441952, 1.061, (1.545, 55.96)),
    (-1.074559475, 0.1, None),
    (1.473564711, 0.54, (1.584, 29.88)),  # 10
    (0.793155956, 0.742, None),
    (INF, 0.345, (1.517, 64.13)),
    (INF, 0.555, None),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (13.95787, 2.361321e-02, -5.661743e-03, 3.202971e-03, -8.907254e-04, 9.917216e-05, 1.032509e-05, -2.017144e-06, 0.0, 0.0),
    2: (-0.0001994715, 5.284856e-02, -2.792602e-02, 2.728407e-02, -1.953211e-02, 9.057631e-03, -2.226264e-03, 2.160483e-04, 0.0, 0.0),
    4: (-90.0, -2.265473e-02, -1.307003e-03, -5.359273e-02, 1.930448e-01, -6.892629e-01, 1.085981e+00, -6.84611e-01, 0.0, 0.0),
    5: (-0.7032157, -1.169338e-01, -1.297674e-01, -9.952518e-02, 9.402954e-01, -1.583713e+00, 1.109863e+00, -2.956733e-01, 0.0, 0.0),
    6: (-45.61629, -8.607593e-02, -3.117657e-01, 9.250254e-02, 7.270685e-01, -1.171021e+00, 6.872266e-01, -1.382585e-01, 0.0, 0.0),
    7: (-3.233924, 6.256008e-02, -2.639595e-01, 2.574602e-01, -1.032195e-01, -6.65896e-03, 1.399929e-02, -2.197087e-03, 0.0, 0.0),
    8: (-51.09143, -4.888517e-02, 1.423626e-01, -2.650241e-01, 2.486936e-01, -1.237965e-01, 3.094808e-02, -3.039515e-03, 3.563326e-05, -1.358171e-05),
    9: (-1.484877, 1.180281e-01, -2.093647e-01, 2.135643e-01, -1.515244e-01, 6.91682e-02, -1.858878e-02, 2.816882e-03, -2.254766e-04, 7.798246e-06),
    10: (-5.345592, 1.547402e-02, -8.847576e-02, 6.026843e-02, -2.417538e-02, 6.45846e-03, -1.170735e-03, 1.370524e-04, -9.181748e-06, 2.637471e-07),
    11: (-3.006373, -3.07154e-02, -1.715672e-02, 1.574408e-02, -6.073437e-03, 1.373025e-03, -1.936912e-04, 1.672098e-05, -8.055999e-07, 1.6532e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162155B2/embodiment-7")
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
