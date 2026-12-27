"""US10120168B2/embodiment-2: camera lens, 4 elements, 14.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.372, None),  # 1: stop
    (5.938290845, 1.5, (1.544, 55.96)),
    (8.686181682, 0.025, None),
    (8.079988806, 0.403, (1.66, 20.4)),
    (5.271911755, 0.554, None),  # 5
    (5.656216466, 2.231, (1.544, 55.96)),
    (31.96761172, 5.587, None),
    (13.23573939, 2.547, (1.66, 20.4)),
    (7.228268143, 1.853, None),
    (INF, 0.5, (1.517, 64.13)),  # 10
    (INF, 1.297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.793403, 1.161368e-03, -5.556517e-05, 3.052165e-06, -1.554392e-07, 9.134185e-10),
    3: (0.0, -1.806027e-03, 2.96319e-05, -7.088976e-07, -4.510374e-08, 4.838283e-10),
    4: (0.0, 1.511562e-03, -1.586178e-04, 3.393869e-06, -7.116014e-09, -7.546699e-10),
    5: (0.0, 2.293372e-05, -8.227715e-05, 1.311997e-06, -6.16517e-08, -2.450212e-09),
    6: (0.0, -3.506152e-03, 1.124016e-04, -2.538111e-06, 4.129851e-08, -2.548543e-09),
    7: (0.0, -1.583943e-03, 1.734787e-05, 4.011168e-07, -3.247089e-08, 2.584187e-09),
    8: (0.0, -3.508283e-03, -2.399801e-04, 2.832143e-05, -2.770861e-06, 9.256482e-08),
    9: (-1.890456, -3.63904e-03, 4.439825e-05, -5.741665e-06, 3.155094e-07, -4.090998e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10120168B2/embodiment-2")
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
