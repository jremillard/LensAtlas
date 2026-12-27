"""US11828910B2/embodiment-8: wide-angle lens, 5 elements, 2.92 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.009, None),  # 1: stop
    (1.987, 0.665, (1.545, 56.1)),
    (103.236, 0.08, None),
    (INF, 0.185, None),
    (8.922, 0.2, (1.686, 18.4)),  # 5
    (4.785, 0.203, None),
    (-40.233, 0.329, (1.566, 37.4)),
    (1.848, 0.113, None),
    (1.73, 0.563, (1.544, 56)),
    (-1.077, 0.293, None),  # 10
    (4.285, 0.338, (1.545, 56.1)),
    (0.747, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.222, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-12.458, 1.2354e-01, 1.5094e-01, -2.7383e+00, 1.0529e+01, -1.8915e+01, 1.295e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.6593e-01, -3.0381e-01, 1.0891e+00, -3.13e+00, 5.4809e+00, -3.5793e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.223e-01, -5.037e-01, 2.3256e-01, 3.4138e-01, 2.1254e+00, -2.4102e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (14.063, -1.1529e-02, -6.7189e-01, 1.2813e+00, -1.4466e+00, 1.3973e+00, -6.1376e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -3.7376e-01, 9.3812e-01, -1.1749e+00, 2.3908e-01, 1.3551e+00, -2.1557e+00, 1.5587e+00, -4.6266e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-12.885, -4.623e-01, -5.0189e-01, 3.523e+00, -9.5414e+00, 1.5664e+01, -1.5967e+01, 9.798e+00, -3.2804e+00, 4.5603e-01, 0.0, 0.0, 0.0),
    9: (-1.2787, 8.3945e-02, -1.1212e+00, 3.1104e+00, -5.4948e+00, 6.491e+00, -5.2229e+00, 2.8539e+00, -1.0362e+00, 2.3848e-01, -3.1434e-02, 1.806e-03, -1.6946e-06),
    10: (-1.0, 6.1823e-01, -8.2248e-01, 1.0972e+00, -1.1378e+00, 8.0423e-01, -3.7674e-01, 1.1514e-01, -2.2064e-02, 2.4037e-03, -1.134e-04, 0.0, 0.0),
    11: (0.35039, -4.8727e-01, 4.6632e-03, 7.692e-01, -1.141e+00, 9.4478e-01, -5.1294e-01, 1.9004e-01, -4.8337e-02, 8.3033e-03, -9.2027e-04, 5.9389e-05, 0.0),
    12: (-4.3978, -3.5776e-01, 3.8211e-01, -2.6007e-01, 1.101e-01, -2.339e-02, -2.1399e-03, 3.1888e-03, -1.0671e-03, 1.976e-04, -2.1779e-05, 1.3392e-06, -3.5449e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-8")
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
