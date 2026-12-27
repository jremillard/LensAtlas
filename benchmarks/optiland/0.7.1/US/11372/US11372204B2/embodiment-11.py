"""US11372204B2/embodiment-11: miniature camera lens, 6 elements, 5.89 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.89 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.507, None),  # 1: stop
    (1.549, 0.84, (1.545, 56.1)),
    (71.501, 0.03, None),
    (9.88, 0.21, (1.66, 20.4)),
    (2.795, 0.386, None),  # 5
    (INF, 0.314, None),
    (10.432, 0.301, (1.614, 26)),
    (9.328, 0.077, None),
    (INF, 0.288, None),
    (-9.12, 0.289, (1.669, 19.5)),  # 10
    (-4.872, 0.035, None),
    (-5.471, 0.25, (1.544, 56)),
    (17.982, 1.082, None),
    (-3.287, 0.462, (1.534, 55.9)),
    (-11.088, 0.2, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6207, 3.5918e-03, 4.6267e-02, -1.1701e-01, 1.7101e-01, -1.4053e-01, 5.7833e-02, -1.0095e-02, 0.0, 0.0),
    3: (0.0, -1.4077e-01, 8.51e-01, -1.9773e+00, 2.3414e+00, -1.5552e+00, 5.5409e-01, -8.3086e-02, 0.0, 0.0),
    4: (23.29, -8.2673e-02, 8.576e-01, -1.8728e+00, 1.9007e+00, -9.3992e-01, 1.8683e-01, 0.0, 0.0, 0.0),
    5: (-31.737, 2.4431e-01, -5.0513e-02, 1.076e-01, -4.5494e-01, 6.0794e-01, -2.4496e-01, 0.0, 0.0, 0.0),
    7: (-89.288, 3.1018e-02, 1.4772e-01, -1.0873e-01, 1.2863e-01, -1.4336e-01, 9.52e-02, 0.0, 0.0, 0.0),
    8: (0.0, -6.8673e-02, 1.202e-01, 1.1252e-01, -3.4258e-01, 2.8714e-01, -8.3394e-02, 0.0, 0.0, 0.0),
    10: (0.0, -2.3199e-01, -4.3897e-01, 1.471e+00, -3.0568e+00, 4.2014e+00, -3.937e+00, 1.6818e+00, 0.0, 0.0),
    11: (-33.127, -6.4691e-02, -1.7215e+00, 6.498e+00, -1.2155e+01, 1.267e+01, -7.1951e+00, 1.7622e+00, 0.0, 0.0),
    12: (5.8965, 1.6394e-02, -1.5316e+00, 6.1309e+00, -1.1394e+01, 1.1248e+01, -5.7812e+00, 1.205e+00, 0.0, 0.0),
    13: (0.0, -9.2587e-02, 1.7245e-01, -2.0705e-01, 1.4865e-01, -6.9154e-02, 1.7634e-02, -1.8744e-03, 0.0, 0.0),
    14: (-2.0989, -1.1194e-01, 1.1851e-01, -6.4047e-02, 1.5787e-02, 4.3383e-03, -4.4019e-03, 1.3262e-03, -1.8624e-04, 1.0338e-05),
    15: (-37.828, -1.3282e-01, 1.1145e-01, -7.369e-02, 3.6708e-02, -1.3888e-02, 3.7795e-03, -6.6638e-04, 6.6847e-05, -2.9005e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372204B2/embodiment-11")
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
