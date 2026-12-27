"""US9958643B2/embodiment-6: miniature camera lens, 4 elements, 1.329 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.329 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.852727177, 0.175, (1.584, 29.88)),  # 1
    (0.831996164, 0.091, None),
    (INF, 0.054, None),  # 3: stop
    (0.761891411, 0.289, (1.545, 55.96)),
    (-3.904738276, 0.165, None),  # 5
    (-0.361643479, 0.175, (1.642, 22.46)),
    (-0.367957202, 0.05, None),
    (0.829526508, 0.175, (1.642, 22.46)),
    (0.537691373, 0.133, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-15.57647, 3.496099e+00, -1.127991e+02, 3.028273e+03, -5.234801e+04, 5.430169e+05, -3.29419e+06, 1.075724e+07, -1.459442e+07, 1.874288e+01),
    2: (-32.77776, 4.07062e+00, -3.227539e+01, -2.350251e+03, 8.78511e+04, -1.475501e+06, 1.338238e+07, -6.336433e+07, 1.229646e+08, 0.0),
    4: (-0.2789439, -1.04547e+00, -2.564283e+01, 1.176839e+03, -3.996886e+04, 7.157242e+05, -7.321641e+06, 3.923895e+07, -8.582584e+07, 0.0),
    5: (-28.3668, -1.071473e+00, -5.128397e+01, 1.010546e+03, -2.036338e+04, 2.273671e+05, -1.326611e+06, 3.816418e+06, -4.104192e+06, 0.0),
    6: (-0.8227774, -7.042761e-02, 4.173408e+01, -2.176985e+03, 3.762443e+04, -2.413331e+05, 3.738232e+05, 2.097561e+06, -6.82218e+06, 0.0),
    7: (-1.160439, -1.595838e+00, 5.861257e+01, -6.395381e+02, -1.481922e+03, 1.134396e+05, -9.795245e+05, 3.40794e+06, -4.349295e+06, 0.0),
    8: (-51.34444, -4.577708e-01, -1.934862e+01, 1.955137e+02, -1.52958e+03, 1.081871e+04, -5.450324e+04, 1.527241e+05, -1.771508e+05, 0.0),
    9: (-10.33455, -2.412686e+00, 1.478557e+01, -1.211551e+02, 7.099192e+02, -2.582762e+03, 5.449786e+03, -6.031428e+03, 2.609779e+03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958643B2/embodiment-6")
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
