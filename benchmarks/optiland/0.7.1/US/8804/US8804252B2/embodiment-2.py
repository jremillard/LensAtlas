"""US8804252B2/embodiment-2: miniature camera lens, 4 elements, 1.2 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.2 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (0.89192, 0.351, (1.544, 55.9)),
    (-1.22114, 0.03, None),
    (16.7588, 0.2, (1.633, 23.4)),
    (0.95257, 0.108, None),  # 5
    (-0.74986, 0.281, (1.544, 55.9)),
    (-0.55041, 0.03, None),
    (0.64702, 0.25, (1.543, 56.5)),
    (0.57896, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.157, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6406, 7.09529e-01, 8.13531e-01, -1.18334e+01, 4.62463e+01, 0.0, 0.0, 0.0),
    3: (-58.8785, 2.854e-01, -3.34238e+00, -5.95591e+01, 4.1753e+02, 0.0, 0.0, 0.0),
    4: (-90.0, 1.97301e+00, -5.11382e+01, 2.48955e+02, -9.10502e+02, 3.0402e+03, 0.0, 0.0),
    5: (2.65003, -9.66871e-01, -2.04165e+01, -7.61802e+01, 9.33548e+02, -1.94303e+03, 0.0, 0.0),
    6: (-11.658, 1.44851e+00, -3.08664e+00, 5.19175e+01, -6.42607e+02, 2.99508e+03, 1.80029e+03, -2.77842e+04),
    7: (-3.9321, -2.27529e+00, 2.5637e+01, -6.44363e+01, 1.57352e+02, 2.22576e+03, -5.61531e+03, -2.13467e+04),
    8: (-8.84492, -1.50818e+00, 4.84672e+00, -3.4509e+01, 2.7411e+02, -1.85256e+03, 7.73724e+03, -1.42535e+04),
    9: (-0.992197, -4.6147e+00, 1.62681e+01, -5.15273e+01, 4.77502e+01, 2.5875e+02, -8.80357e+02, 6.88423e+04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8804252B2/embodiment-2")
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
