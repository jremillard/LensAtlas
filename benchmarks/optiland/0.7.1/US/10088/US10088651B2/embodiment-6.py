"""US10088651B2/embodiment-6: miniature camera lens, 4 elements, 1.039 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.039 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (0.870537963, 0.208, (1.545, 55.96)),
    (40.33759055, -0.01, None),
    (INF, 0.118, None),
    (7.658658949, 0.17, (1.642, 22.46)),  # 5
    (5.772027371, 0.049, None),
    (-1.153803322, 0.35, (1.545, 55.96)),
    (-0.251943754, 0.03, None),
    (41.40439786, 0.172, (1.642, 22.46)),
    (0.372940134, 0.152, None),  # 10
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.1, None),
    (INF, 0.085, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5363399, 9.000076e-01, -2.648097e+01, 2.073678e+02, -7.249114e+02, -2.971076e+02, 0.0, 0.0, 0.0, 0.0),
    3: (0.0000003835313, -8.233877e-01, -6.904249e+00, 3.94867e+00, 3.020193e+02, -1.878272e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -5.372092e+00, 1.389817e+02, -2.857772e+03, 2.979941e+04, -1.514724e+05, 2.992026e+05, 0.0, 0.0, 0.0),
    6: (-28.02215, -1.560763e+00, 7.574107e+01, -1.150671e+03, 7.808788e+03, -2.594639e+04, 3.415806e+04, 0.0, 0.0, 0.0),
    7: (-1.051471, -1.84002e-01, 1.1857e+02, -1.83728e+03, 1.365275e+04, -5.701018e+04, 1.319736e+05, -1.327236e+05, 0.0, 0.0),
    8: (-4.593213, -2.211643e+00, 1.358605e+02, -4.476085e+03, 7.669061e+04, -7.72352e+05, 4.751543e+06, -1.755577e+07, 3.579891e+07, -3.094006e+07),
    9: (-22.77154, 1.560227e+01, -3.042247e+02, 3.147881e+03, -2.044915e+04, 8.507421e+04, -2.28531e+05, 3.92635e+05, -4.090689e+05, 2.056724e+05),
    10: (-0.8036488, -7.539754e+00, 3.277448e+01, -1.314615e+02, 3.910479e+02, -9.556368e+02, 1.938372e+03, -2.879042e+03, 2.562386e+03, -9.943657e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10088651B2/embodiment-6")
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
