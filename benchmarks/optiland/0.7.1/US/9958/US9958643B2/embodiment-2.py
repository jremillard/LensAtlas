"""US9958643B2/embodiment-2: miniature camera lens, 4 elements, 1.323 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.323 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.815155869, 0.175, (1.515, 56.55)),  # 1
    (1.16843349, 0.051, None),
    (INF, 0.066, None),  # 3: stop
    (0.599339272, 0.45, (1.544, 55.96)),
    (-1.411016917, 0.133, None),  # 5
    (-0.317760089, 0.187, (1.642, 22.46)),
    (-0.356324528, 0.05, None),
    (1.400960481, 0.238, (1.642, 22.46)),
    (0.686143826, 0.219, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-21.00896, -1.034815e+00, -1.467293e+01, 4.84622e+02, -7.102825e+03, 5.884002e+04, -2.820526e+05, 7.245452e+05, -7.701193e+05, 1.874256e+01),
    2: (-31.1765, -1.247743e+00, -3.933644e+01, 1.049222e+03, -1.234792e+04, 5.356074e+04, 1.558329e+05, -2.134561e+06, 5.176547e+06, 0.0),
    4: (-0.6594072, -2.144582e+00, -2.397809e+01, 1.46654e+03, -4.393327e+04, 7.002153e+05, -6.248007e+06, 2.912419e+07, -5.535295e+07, 0.0),
    5: (-5.74934, -5.564182e-01, -5.601046e+01, 7.715029e+02, -8.580555e+03, 6.735915e+04, -2.902619e+05, 5.267012e+05, -1.326747e+05, 0.0),
    6: (-1.293538, 5.280891e+00, -4.929357e+01, -5.52467e+02, 2.181848e+04, -2.298819e+05, 1.176507e+06, -3.006163e+06, 3.050941e+06, 0.0),
    7: (-1.778968, 7.147752e+00, -1.152802e+02, 1.188148e+03, -6.205622e+03, 2.212051e+04, -6.949962e+04, 1.681686e+05, -1.9066e+05, 0.0),
    8: (-0.09958872, 2.668792e+00, -1.053723e+02, 1.164018e+03, -7.629138e+03, 3.098893e+04, -7.777603e+04, 1.168351e+05, -9.146103e+04, 0.0),
    9: (-9.720777, -6.993487e-01, -9.822777e+00, 9.374187e+01, -4.377047e+02, 1.160682e+03, -1.720966e+03, 1.259258e+03, -3.228384e+02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958643B2/embodiment-2")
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
