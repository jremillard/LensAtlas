"""US10663693B2/embodiment-9: miniature camera lens, 7 elements, 4.2 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.41, None),  # 1: stop
    (1.907, 0.573, (1.544, 55.9)),
    (8.423, 0.03, None),
    (3.339, 0.15, (1.639, 23.5)),
    (2.168, 0.323, None),  # 5
    (INF, 0.122, None),
    (4.108, 0.206, (1.671, 19.3)),
    (2.715, 0.069, None),
    (4.987, 0.769, (1.544, 55.9)),
    (-35.016, 0.313, None),  # 10
    (-30.066, 0.307, (1.56, 43.3)),
    (11.923, 0.076, None),
    (1.515, 0.307, (1.544, 55.9)),
    (4.233, 0.63, None),
    (2.057, 0.329, (1.544, 55.9)),  # 15
    (1.031, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.377, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.68901, 1.5706e-02, -2.5985e-03, 1.2345e-02, -2.1716e-02, 1.7447e-02, -5.7817e-03, 0.0, 0.0, 0.0),
    3: (35.82, -8.0125e-02, 1.5605e-01, -2.0104e-01, 1.5577e-01, -6.8998e-02, 1.1846e-02, 0.0, 0.0, 0.0),
    4: (-1.7632, -1.4615e-01, 2.5575e-01, -2.736e-01, 2.1504e-01, -1.043e-01, 2.2817e-02, 0.0, 0.0, 0.0),
    5: (-0.70952, -8.7217e-02, 1.1647e-01, -6.9281e-02, 2.6212e-02, -4.9719e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-90.0, 8.6773e-03, -1.6166e-01, 2.106e-01, -2.1791e-01, 1.1836e-01, -2.701e-02, 0.0, 0.0, 0.0),
    8: (-27.97, -5.73e-03, -1.1915e-01, 1.7225e-01, -1.623e-01, 7.837e-02, -1.3425e-02, 0.0, 0.0, 0.0),
    9: (-11.733, -5.9177e-02, -1.4554e-02, 8.3785e-02, -8.5964e-02, 4.0167e-02, -7.0596e-03, 0.0, 0.0, 0.0),
    10: (-90.0, -2.8535e-02, -2.6049e-02, -1.2262e-02, 2.9561e-02, -1.6103e-02, 2.7654e-03, 0.0, 0.0, 0.0),
    11: (-90.0, 1.8421e-03, 2.458e-02, -6.6265e-02, 2.0944e-02, 9.3129e-03, -6.7196e-03, 1.061e-03, 0.0, 0.0),
    12: (33.421, -3.0039e-01, 3.2988e-01, -2.5657e-01, 1.0962e-01, -2.3372e-02, 2.119e-03, -3.9119e-05, 0.0, 0.0),
    13: (-2.7162, -5.6042e-02, 6.7432e-02, -1.8119e-01, 1.8133e-01, -1.1264e-01, 4.678e-02, -1.2547e-02, 1.9365e-03, -1.2841e-04),
    14: (-50.782, 2.9956e-01, -3.7008e-01, 2.1899e-01, -8.462e-02, 2.234e-02, -3.9283e-03, 4.3262e-04, -2.6461e-05, 6.646e-07),
    15: (-13.946, -3.3619e-01, 1.8421e-01, -7.6134e-02, 2.8756e-02, -8.1963e-03, 1.5314e-03, -1.7464e-04, 1.1027e-05, -2.9588e-07),
    16: (-4.8364, -2.0712e-01, 1.2977e-01, -6.0223e-02, 1.9946e-02, -4.5791e-03, 7.0427e-04, -6.9062e-05, 3.9051e-06, -9.6814e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10663693B2/embodiment-9")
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
