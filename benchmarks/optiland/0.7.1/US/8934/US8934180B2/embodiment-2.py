"""US8934180B2/embodiment-2: miniature camera lens, 5 elements, 1.88 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.88 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (1.368, 0.34, (1.544, 55.9)),
    (-4.015, 0.075, None),
    (-2.843, 0.326, (1.544, 55.9)),
    (-1.523, 0.162, None),  # 5
    (-0.644, 0.223, (1.639, 23.5)),
    (-1.543, 0.03, None),
    (-5.263, 0.303, (1.544, 55.9)),
    (-1.152, 0.062, None),
    (0.619, 0.317, (1.535, 55.7)),  # 10
    (0.452, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.1481, 1.0395e-01, -1.9222e+00, 7.9474e+00, -4.2722e+01, -6.3949e+01, 5.4655e+02, -9.7657e+02),
    3: (9.4348, -7.7943e-01, -1.8662e+00, 3.1506e-01, 9.2736e+00, -6.1336e+01, 5.6165e+01, 8.8938e-01),
    4: (-0.69408, -9.1371e-01, 1.1373e+00, -2.8802e+01, 1.7709e+02, -5.6045e+02, 7.7262e+02, -7.1099e-02),
    5: (-24.401, -1.6153e+00, 9.4052e-01, -3.4411e+00, 1.2051e+01, 9.6965e-01, -2.278e+01, -1.5101e+01),
    6: (-1.1167, -2.061e+00, 5.3342e+00, -3.3705e+00, 3.4375e+01, -1.1605e+02, 1.0846e+02, -1.1963e+01),
    7: (-1.4658, -1.3573e+00, 3.2777e+00, -6.5027e-01, -2.3408e+00, 3.7763e+00, -4.2222e+00, 2.6677e+00),
    8: (23.068, 2.353e+00, -1.1152e+01, 3.4741e+01, -7.3694e+01, 8.8055e+01, -4.5346e+01, 8.6201e-01),
    9: (-0.91786, 2.3417e+00, -4.1777e+00, 2.27e+00, 2.0709e+00, -3.6651e+00, 1.8539e+00, -2.984e-01),
    10: (-1.7895, -1.4174e+00, 2.845e+00, -4.1957e+00, 3.7273e+00, -1.918e+00, 5.2787e-01, -5.9031e-02),
    11: (-3.4218, -5.3828e-01, 8.4225e-01, -1.0536e+00, 7.9186e-01, -3.454e-01, 7.7092e-02, -6.8118e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934180B2/embodiment-2")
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
