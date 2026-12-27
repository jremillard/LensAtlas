"""US11099358B2/embodiment-1: wide-angle lens, 6 elements, 2.33 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.33 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-25.693, 0.227, (1.545, 56.1)),  # 1
    (4.075, 0.488, None),
    (INF, -0.008, None),  # 3: stop
    (4.242, 0.756, (1.545, 56.1)),
    (-1.386, 0.035, None),  # 5
    (INF, 0.035, None),
    (2.814, 0.2, (1.656, 21.3)),
    (1.464, 0.256, None),
    (-65.757, 1.293, (1.545, 56.1)),
    (-1.011, 0.035, None),  # 10
    (-33.333, 0.296, (1.639, 23.5)),
    (-19.463, 0.187, None),
    (60.792, 0.424, (1.614, 26)),
    (1.062, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (90.0, 4.3994e-01, -3.763e-01, 2.7347e-01, -2.1753e-03, -1.5728e-01, 5.6875e-02, 0.0, 0.0, 0.0),
    2: (19.76, 5.874e-01, -7.0037e-02, -1.2312e+00, 4.5461e+00, -4.6228e+00, 5.4786e-01, 3.8578e-12, 0.0, 0.0),
    4: (-9.118, 3.9881e-02, -7.1823e-02, 3.8298e-02, -4.9735e-01, 6.6906e-10, 0.0, 0.0, 0.0, 0.0),
    5: (-0.88715, -2.0733e-02, 6.412e-02, -7.114e-01, 9.1183e-01, -5.7706e-01, 1.742e-11, 0.0, 0.0, 0.0),
    7: (-31.712, -2.6351e-01, 6.9218e-01, -1.922e+00, 2.9614e+00, -2.8573e+00, 1.2538e+00, 5.588e-12, 0.0, 0.0),
    8: (-4.3691, -3.5328e-01, 8.7127e-01, -1.6493e+00, 1.8847e+00, -1.2536e+00, 3.6813e-01, 4.9236e-11, 0.0, 0.0),
    9: (-99.0, 3.8228e-02, 2.3761e-02, -1.3193e-01, 2.3792e-01, -2.217e-01, 9.6377e-02, -1.6239e-02, 0.0, 0.0),
    10: (-0.98957, 1.9753e-01, -4.8577e-02, -1.8941e-01, 2.5274e-01, -1.5613e-01, 5.3546e-02, -7.585e-03, 0.0, 0.0),
    11: (90.0, -1.8408e-01, 6.6139e-01, -1.0183e+00, 7.8159e-01, -3.6565e-01, 9.2431e-02, -8.6271e-03, 0.0, 0.0),
    12: (29.575, -2.2018e-01, 6.1529e-01, -7.4007e-01, 4.5609e-01, -1.541e-01, 2.6967e-02, -1.5233e-03, -1.8454e-04, 2.2862e-05),
    13: (-99.0, -1.8041e-01, -1.3187e-02, 1.1218e-01, -6.8069e-02, 1.9939e-02, -3.233e-03, 2.7979e-04, -1.0156e-05, 0.0),
    14: (-0.8723, -4.6704e-01, 3.2943e-01, -1.848e-01, 7.459e-02, -2.1125e-02, 4.0323e-03, -4.8921e-04, 3.3882e-05, -1.0176e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-1")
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
