"""US11249282B2/embodiment-5: miniature camera lens, 7 elements, 3.93 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.56, None),  # 1: stop
    (1.8, 0.797, (1.545, 56.1)),
    (4.174, 0.14, None),
    (2.339, 0.23, (1.669, 19.5)),
    (2.08, 0.194, None),  # 5
    (INF, 0.108, None),
    (8.055, 0.471, (1.544, 56)),
    (-4.371, 0.035, None),
    (-4.238, 0.27, (1.669, 19.5)),
    (32.655, 0.226, None),  # 10
    (4.927, 0.305, (1.669, 19.5)),
    (2.097, 0.079, None),
    (2.383, 0.484, (1.639, 23.5)),
    (-2.27, 0.248, None),
    (62.539, 0.34, (1.584, 28.2)),  # 15
    (1.315, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.434, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.99448, 2.2734e-02, -1.8911e-02, 4.8903e-02, -5.351e-02, 2.8583e-02, -6.2256e-03, 0.0, 0.0, 0.0),
    3: (-27.642, -9.7878e-02, 1.3405e-01, -1.3271e-01, 8.7138e-02, -3.4323e-02, 5.4395e-03, 0.0, 0.0, 0.0),
    4: (-4.7628, -2.4916e-01, 2.2732e-01, -1.436e-01, 1.0246e-01, -5.8459e-02, 1.4728e-02, 0.0, 0.0, 0.0),
    5: (-6.7823, -1.3158e-01, 1.4082e-01, -1.6145e-01, 2.2527e-01, -1.721e-01, 5.0292e-02, 0.0, 0.0, 0.0),
    7: (36.194, -4.6751e-02, -3.5106e-02, -2.7018e-02, 7.7892e-03, 2.1091e-03, -2.8684e-03, 0.0, 0.0, 0.0),
    8: (-10.457, 1.4184e-01, -8.4478e-01, 1.7209e+00, -1.9393e+00, 1.0898e+00, -2.4e-01, 0.0, 0.0, 0.0),
    9: (4.8902, 1.048e-01, -7.1648e-01, 1.4704e+00, -1.4206e+00, 5.5494e-01, 1.7249e-02, -4.6041e-02, 0.0, 0.0),
    10: (0.0, -5.1552e-02, -1.0869e-01, 1.9079e-01, -1.1991e-01, 1.485e-02, 6.1604e-03, 0.0, 0.0, 0.0),
    11: (4.2211, -2.5429e-01, 4.539e-01, -6.9017e-01, 5.9498e-01, -2.8409e-01, 6.3743e-02, -4.5118e-03, 0.0, 0.0),
    12: (-9.0776, -3.4864e-01, 4.2108e-01, -5.0544e-01, 3.6036e-01, -1.3807e-01, 2.7131e-02, -2.1719e-03, 0.0, 0.0),
    13: (0.0097895, -6.6509e-02, -1.0563e-01, 1.9258e-01, -2.668e-01, 1.7501e-01, -5.6222e-02, 8.685e-03, -4.8851e-04, -6.2719e-06),
    14: (-26.423, 9.3838e-02, -2.1728e-02, -4.7562e-02, 1.3763e-02, 8.641e-03, -5.0937e-03, 9.3935e-04, -5.9538e-05, -9.9622e-08),
    15: (0.0, -3.0043e-01, 9.0898e-02, 3.4896e-02, -2.7749e-02, 7.3944e-03, -1.0063e-03, 7.0301e-05, -2.0048e-06, 0.0),
    16: (-7.8836, -2.1077e-01, 1.5017e-01, -7.755e-02, 2.7413e-02, -6.3327e-03, 9.0797e-04, -7.5303e-05, 3.1702e-06, -4.8337e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249282B2/embodiment-5")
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
