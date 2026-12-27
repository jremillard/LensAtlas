"""US10768394B2/embodiment-8: miniature camera lens, 4 elements, 1.66 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.66 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.123, None),  # 1: stop
    (-0.673, 0.248, (1.536, 56.1)),
    (-0.709, 0.033, None),
    (-9.102, 0.48, (1.535, 56)),
    (-5.701, 0.41, None),  # 5
    (1.976, 0.935, (1.535, 56)),
    (-0.735, 0.361, None),
    (-0.386, 0.573, (1.634, 20.4)),
    (-0.668, 0.687, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5733, 8.9419e-01, -7.617e+00, 9.3082e+01, -4.0173e+02, 0.0, 0.0, 0.0),
    3: (0.46718, 1.113e+00, 8.0609e-01, 1.4739e+01, -1.8985e+01, 0.0, 0.0, 0.0),
    4: (51.118, -1.2375e+00, 3.8213e+00, -2.3031e+01, 8.3471e+01, -9.2333e+01, 0.0, 0.0),
    5: (-3.9143, -1.5365e+00, 2.8499e+00, -1.1785e+01, 3.5627e+01, -6.3672e+01, 4.7213e+01, 0.0),
    6: (-11.099, -4.2057e-01, 1.4388e-01, -1.6438e+00, 1.6975e+00, 9.1417e-01, -1.0267e+00, 0.0),
    7: (-0.85594, 4.4052e-01, -9.7826e-01, 8.4167e-01, -1.9725e-01, -2.9976e-01, 2.3869e-01, 0.0),
    8: (-2.0641, -2.1988e-02, -5.6397e-01, 1.4949e+00, -1.3949e+00, 6.0703e-01, -1.0351e-01, 0.0),
    9: (-2.2303, 9.2279e-02, -4.123e-01, 6.009e-01, -4.4888e-01, 1.7762e-01, -3.2011e-02, 1.4948e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-8")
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
