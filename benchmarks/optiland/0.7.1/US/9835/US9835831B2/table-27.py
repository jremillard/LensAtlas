"""US9835831B2/table-27: miniature camera lens, 7 elements, 8.161 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.161 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.49584781, 6.025, (1.565, 58)),  # 1
    (-7.889849611, 0.05, None),
    (6.202752831, 1.682, (1.65, 21.4)),
    (5.057989171, 0.631, None),
    (8.240060359, 1.212, (1.514, 56.8)),  # 5
    (21.84929863, 0.068, None),
    (INF, 0.629, None),  # 7: stop
    (-6.108818989, 0.488, (1.65, 21.4)),
    (-9.157845181, 0.326, None),
    (20.67646082, 3.348, (1.565, 58)),  # 10
    (-10.32046019, 1.729, None),
    (-176.4958843, 0.903, (1.565, 58)),
    (-6.934869515, 2.265, None),
    (-8.974395123, 0.802, (1.65, 21.4)),
    (14.60939939, 0.8, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.347, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.207639, 1.787113e-05, 1.852201e-07, 5.48601e-09, -4.623e-11, -1.5e-13, 0.0),
    2: (-8.299802, 3.826449e-05, 1.05024e-06, 3.22327e-09, 7.7925e-10, -2.228e-11, 1.4e-13),
    3: (-2.006712, -2.135562e-04, 3.067715e-05, -9.728463e-07, 4.669697e-08, 2.4971e-09, -7.056e-11),
    4: (0.02810153, -3.588632e-03, 1.644906e-04, -1.408052e-06, -1.070802e-07, 6.63767e-09, 1.20499e-09),
    5: (0.0721931, 1.03732e-03, -5.241587e-05, 2.694087e-06, 8.063412e-08, -6.67301e-09, -5.1211e-10),
    6: (25.24126, -1.204794e-03, -9.277654e-05, 1.860634e-06, 9.902109e-08, -2.37454e-09, -4.034e-11),
    8: (-8.361677, 2.089626e-03, -4.819963e-07, -1.817734e-06, 3.982788e-08, 8.88723e-09, -4.539e-11),
    9: (-19.96249, 3.783662e-03, 2.054378e-05, 9.686901e-07, 1.722921e-08, -3.36461e-09, -1.5021e-10),
    10: (23.17494, -1.570957e-03, -2.582997e-05, 2.275732e-07, -4.870903e-08, -3.4796e-10, 2.2798e-10),
    11: (-2.880295, -1.788279e-03, -2.522595e-05, -7.370659e-07, 2.987693e-08, 7.5047e-10, -1.2493e-10),
    12: (-50.0, -7.011103e-04, -8.941617e-06, -6.887843e-07, -2.363911e-08, 3.593e-11, 7.625e-11),
    13: (-3.731277, 3.908411e-04, -1.004588e-05, 6.89274e-09, -5.87878e-09, -5.4098e-10, 5.881e-11),
    14: (1.196856, -1.217226e-03, 2.950368e-05, 3.805125e-07, -1.304821e-08, -6.4745e-10, 6.51e-12),
    15: (-50.0, -8.358329e-04, -6.544913e-06, -3.514799e-08, 5.7939e-10, 2.02e-11, 6.1e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835831B2/table-27")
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
