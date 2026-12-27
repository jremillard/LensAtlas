"""US11977273B2/embodiment-2: miniature camera lens, 3 elements, 1.26 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.26 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.066, None),  # 1: stop
    (0.595, 0.288, (1.544, 56)),
    (-7.403, 0.135, None),
    (-0.365, 0.155, (1.643, 22.5)),
    (-0.423, 0.121, None),  # 5
    (1.114, 0.193, (1.544, 56)),
    (0.732, 0.103, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.13, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6053, -8.5255e-01, 4.2525e+01, -6.8305e+02, 5.0635e+03, -5.465e+04, 6.3839e+05, -3.064e+06),
    3: (63.351, -1.3898e+00, -3.6562e+01, 1.9974e+02, 6.5645e+02, -6.2402e+03, -6.892e+04, 2.8933e+05),
    4: (-0.88292, -1.3801e+00, 1.6213e+01, 7.6463e+02, -6.0966e+03, 2.6883e+03, 5.6132e+04, -1.944e+05),
    5: (-2.7475, -3.2866e+00, 4.4679e+01, 4.9672e+01, 6.9302e+02, -7.7977e+03, 5.5869e+03, -1.017e+04),
    6: (2.7352, -5.1094e+00, 2.3024e+01, -8.6378e+01, 1.0846e+01, 6.1827e+02, -3.8048e+02, -5.1441e+03),
    7: (-10.89, -1.8046e+00, 4.2517e+00, -9.1283e+00, 7.5839e+00, -6.9477e+01, 3.1037e+02, -4.5063e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11977273B2/embodiment-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 7, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
