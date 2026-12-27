"""US10088651B2/embodiment-2: miniature camera lens, 4 elements, 1.049 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.049 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.014, None),  # 1: stop
    (0.837960223, 0.205, (1.545, 55.96)),
    (-18.59033378, -0.01, None),
    (INF, 0.081, None),
    (21.52043025, 0.17, (1.642, 22.46)),  # 5
    (6.477344999, 0.071, None),
    (-0.828212175, 0.353, (1.545, 55.96)),
    (-0.231775244, 0.031, None),
    (-6.44303842, 0.182, (1.642, 22.46)),
    (0.376358575, 0.147, None),  # 10
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.000000709887, -2.71279e-02, -6.386616e+00, -2.245655e+02, 3.919082e+03, -2.560897e+04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.000000007916005, -1.321686e+00, -3.261648e+01, 2.403938e+02, -1.425636e+03, 7.860418e+02, 0.0, 0.0, 0.0, 0.0),
    5: (-0.0000001008458, -3.188798e+00, 4.360597e+01, -1.6e+03, 1.991105e+04, -1.198133e+05, 2.992026e+05, 0.0, 0.0, 0.0),
    6: (-0.000000004307876, 3.498128e-01, 2.46978e+01, -6.083599e+02, 5.816788e+03, -2.745636e+04, 4.957855e+04, 0.0, 0.0, 0.0),
    7: (-0.9863567, -5.117665e-01, 1.138201e+02, -2.058942e+03, 2.090531e+04, -1.20582e+05, 3.60267e+05, -4.296466e+05, 0.0, 0.0),
    8: (-3.891665, -3.455699e+00, 1.508791e+02, -4.82245e+03, 8.092848e+04, -7.988709e+05, 4.837234e+06, -1.766785e+07, 3.579891e+07, -3.094006e+07),
    9: (-22.77155, 1.606509e+01, -3.125691e+02, 3.244658e+03, -2.107312e+04, 8.746492e+04, -2.333348e+05, 3.964004e+05, -4.090689e+05, 2.056724e+05),
    10: (-0.799245, -7.832275e+00, 3.501337e+01, -1.381333e+02, 3.934555e+02, -9.181633e+02, 1.855243e+03, -2.826134e+03, 2.562386e+03, -9.943657e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10088651B2/embodiment-2")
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
