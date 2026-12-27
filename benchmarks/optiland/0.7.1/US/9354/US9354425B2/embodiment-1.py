"""US9354425B2/embodiment-1: wide-angle lens, 4 elements, 0.74 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.74 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.359, 0.3, (1.613, 59)),  # 1
    (1.114, 0.725, None),
    (-2.18, 0.74, (1.64, 23.3)),
    (-1.536, 0.17, None),
    (INF, 0.22, None),  # 5: stop
    (1.198, 0.847, (1.535, 55.7)),
    (-0.645, 0.111, None),
    (-0.337, 0.471, (1.634, 23.8)),
    (-0.446, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.0866, -1.5939e-02, 1.3334e-02, -7.3368e-03, 1.5827e-03, 0.0, 0.0, 0.0),
    2: (0.88882, -3.0738e-01, 1.3359e-01, 7.8721e-01, -1.5876e+00, 0.0, 0.0, 0.0),
    3: (-2.1991, -1.7926e-01, 1.8236e+00, -1.0315e+01, 1.4305e+01, -3.2235e-01, 3.2946e+00, -3.0956e+00),
    4: (-80.022, -2.0696e+00, 1.0438e+01, -3.943e+01, 4.5976e+01, 0.0, 0.0, 0.0),
    6: (-2.005, -3.9002e-01, -1.3809e+01, 3.2341e+02, -5.2182e+03, 4.6528e+04, -2.0833e+05, 3.6492e+05),
    7: (-0.62863, -1.031e+00, -2.1711e+00, -3.3906e+01, 4.8727e+02, -2.157e+03, 4.4202e+03, -3.6676e+03),
    8: (-1.2355, -7.911e-01, 1.3846e+01, -1.0165e+02, 5.0853e+02, -1.3587e+03, 1.7294e+03, -8.3694e+02),
    9: (-3.3466, -2.2144e+00, 1.4151e+01, -3.0438e+01, 2.7071e+01, 1.3448e+01, -5.6235e+01, 3.9481e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9354425B2/embodiment-1")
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
