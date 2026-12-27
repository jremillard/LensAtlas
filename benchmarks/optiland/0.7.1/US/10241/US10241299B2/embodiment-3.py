"""US10241299B2/embodiment-3: miniature camera lens, 4 elements, 1.286 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.286 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.868009978, 0.215, (1.642, 22.46)),  # 1
    (0.707624917, 0.053, None),
    (INF, 0.05, None),  # 3: stop
    (0.567584804, 0.333, (1.544, 55.96)),
    (-5.414461091, 0.147, None),  # 5
    (-0.48514482, 0.181, (1.642, 22.46)),
    (-1.125341151, 0.043, None),
    (0.357017786, 0.214, (1.544, 55.96)),
    (0.424171789, 0.112, None),
    (INF, 0.145, (1.517, 64.13)),  # 10
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (3.011046, -1.584874e+00, -3.493302e+00, 8.527035e+01, -1.705693e+03, 1.353453e+04, -4.907557e+04, 4.929382e+04, 0.0, 0.0),
    2: (0.8496212, -1.575769e+00, -1.438603e+02, 7.439546e+03, -2.145369e+05, 3.644107e+06, -3.623565e+07, 1.951413e+08, -4.394361e+08, 0.0),
    4: (-0.1996345, -2.453892e+00, 5.114119e+01, -1.753944e+03, 3.387635e+04, -3.947436e+05, 2.656989e+06, -9.396008e+06, 1.333982e+07, 0.0),
    5: (9.323232, 1.750966e+00, -1.383566e+02, 3.509504e+03, -6.043741e+04, 6.521775e+05, -4.439233e+06, 1.88562e+07, -4.505254e+07, 4.460779e+07),
    6: (-14.27646, -5.779057e+00, -5.949332e+01, 3.383935e+03, -7.392323e+04, 9.187637e+05, -6.58808e+06, 2.724978e+07, -6.078502e+07, 5.675468e+07),
    7: (-0.3467853, -8.789686e+00, 1.389542e+02, -1.971735e+03, 2.545067e+04, -2.453477e+05, 1.639636e+06, -6.812768e+06, 1.547528e+07, -1.465264e+07),
    8: (-5.311763, -6.561907e+00, 7.882206e+01, -1.393133e+03, 1.716961e+04, -1.318552e+05, 6.270865e+05, -1.800257e+06, 2.861914e+06, -1.938389e+06),
    9: (-1.493089, -5.011269e+00, 7.583999e+00, 7.209405e+01, -5.373251e+02, 1.451806e+03, -9.362089e+02, -3.674457e+03, 8.300123e+03, -5.263455e+03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241299B2/embodiment-3")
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
