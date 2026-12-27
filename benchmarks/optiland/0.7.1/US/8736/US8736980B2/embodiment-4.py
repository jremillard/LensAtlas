"""US8736980B2/embodiment-4: wide-angle lens, 5 elements, 1.34 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.34 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.129, 0.583, (1.535, 56.3)),  # 1
    (-5.161, 0.426, None),
    (-1.285, 0.24, (1.535, 56.3)),
    (-1.16, -0.045, None),
    (INF, 0.082, None),  # 5: stop
    (1.488, 1.132, (1.544, 55.9)),
    (-0.629, 0.127, None),
    (-0.292, 0.23, (1.64, 23.3)),
    (-1.02, 0.067, None),
    (0.464, 0.408, (1.544, 55.9)),  # 10
    (1.042, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, 1.3496e-01, -3.8217e-02, -7.5214e-04, 1.2473e-02, -5.8602e-03, 1.0027e-03, 0.0),
    2: (-17.703, 5.3948e-01, -3.5155e-01, 6.471e-01, -3.4072e-01, -1.4404e-01, 1.3736e+00, 0.0),
    3: (-7.5654, -1.9724e-01, -2.1682e+00, 1.0495e+01, -3.5199e+01, 3.5927e+01, 9.4154e-07, 0.0),
    4: (-5.3069, -6.521e-01, -8.2009e-01, 1.1064e+01, -4.5931e+01, 3.7781e+01, 3.9951e-08, 0.0),
    6: (-0.52523, -4.0867e-01, 2.9207e+00, -3.1763e+01, 1.9828e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-9.618, -2.7616e+00, 9.1514e+00, -2.347e+01, 3.6043e+01, -2.9177e+01, 9.4874e+00, 0.0),
    8: (-3.5706, -3.3951e+00, 1.882e+01, -5.7231e+01, 9.4857e+01, -8.0072e+01, 2.4646e+01, 0.0),
    9: (-0.056184, -7.2378e-01, 6.7647e+00, -1.5894e+01, 2.0826e+01, -1.4716e+01, 4.3887e+00, 1.685e-02),
    10: (-5.927, 2.3102e-02, -4.5728e-01, 7.88e-01, -8.0582e-01, 4.7192e-01, -1.4132e-01, 0.0),
    11: (-0.75978, -2.8104e-01, -2.3021e-01, 5.9996e-01, -6.0721e-01, 3.2577e-01, -9.2094e-02, 1.0827e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736980B2/embodiment-4")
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
