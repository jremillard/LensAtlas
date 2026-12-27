"""US9733455B1/embodiment-7: wide-angle lens, 6 elements, 0.95 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.95 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.443, 0.413, (1.544, 55.9)),  # 1
    (0.666, 0.769, None),
    (2.319, 0.204, (1.66, 20.4)),
    (-100.0, 0.295, None),
    (INF, -0.027, None),  # 5: stop
    (2.523, 0.413, (1.544, 55.9)),
    (-1.154, 0.05, None),
    (-3.918, 0.3, (1.66, 20.4)),
    (1.912, 0.07, None),
    (3.474, 0.852, (1.544, 55.9)),  # 10
    (-0.537, 0.207, None),
    (-1.596, 0.3, (1.66, 20.4)),
    (4.452, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.245, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.2942, 1.3761e-01, -9.5727e-02, 2.605e-02, -2.0058e-03, 0.0, 0.0, 0.0),
    2: (-0.60843, 2.4635e-01, 4.6703e-01, -1.2966e+00, 1.4574e+00, -1.4342e+00, 0.0, 0.0),
    3: (-46.873, 3.4403e-01, -9.5824e-01, 1.0891e+00, -4.8086e+00, 5.5399e+00, 0.0, 0.0),
    4: (-90.0, 2.4164e-01, -8.9252e-01, 4.2605e+00, -1.5673e+01, 1.8666e+01, 0.0, 0.0),
    6: (-37.089, 6.5319e-01, 7.5292e-01, -1.3565e+01, 2.7959e+01, -2.5845e+01, 0.0, 0.0),
    7: (-2.1189, -6.1044e-01, 3.4205e+00, -2.2225e+01, 2.5352e+01, -4.8106e+01, 0.0, 0.0),
    8: (-90.0, -1.7014e+00, 5.5995e+00, -3.161e+01, 7.4829e+01, -2.5368e+02, 3.207e+02, 0.0),
    9: (-16.342, -7.6937e-01, 2.3228e+00, -7.9765e+00, 2.1074e+01, -3.1041e+01, 1.8348e+01, 0.0),
    10: (-36.042, -2.5372e-01, 4.5613e-01, -1.0092e+00, 3.9217e+00, -5.8547e+00, 2.6245e+00, 0.0),
    11: (-2.0479, 4.8649e-01, -2.2941e+00, 5.1226e+00, -7.2712e+00, 6.5641e+00, -2.4767e+00, 0.0),
    12: (-0.59773, 1.3878e+00, -4.9442e+00, 9.7412e+00, -1.3563e+01, 1.1641e+01, -5.1857e+00, 9.0872e-01),
    13: (-58.693, 2.4037e-01, -7.5655e-01, 8.0229e-01, -6.1323e-01, 2.9591e-01, -6.8202e-02, 4.8647e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733455B1/embodiment-7")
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
