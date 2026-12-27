"""US9523841B1/embodiment-12: wide-angle lens, 8 elements, 6.35 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.35 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.825, 0.561, (1.55, 50.8)),  # 1
    (6.179, 0.285, None),
    (INF, -0.049, None),  # 3: stop
    (5.715, 0.752, (1.544, 55.9)),
    (-18.51, 0.05, None),  # 5
    (5.659, 0.35, (1.66, 20.3)),
    (3.622, 0.674, None),
    (19.448, 0.77, (1.544, 55.9)),
    (-15.251, 0.103, None),
    (-6.047, 0.5, (1.635, 22.5)),  # 10
    (-33.346, 0.289, None),
    (5.62, 0.777, (1.544, 55.9)),
    (22.29, 0.09, None),
    (3.888, 0.624, (1.567, 40)),
    (5.526, 0.933, None),  # 15
    (3.054, 0.75, (1.544, 55.9)),
    (1.783, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.498, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.3241, -4.4661e-03, -6.7928e-04, 2.0353e-05, -9.0099e-06, 2.0738e-05, -2.0689e-06, -3.1019e-08),
    2: (-6.7299, -1.4856e-02, -5.6862e-03, 8.5146e-03, -5.9052e-03, 2.5823e-03, -6.0079e-04, 5.856e-05),
    4: (0.947, -1.7319e-02, -7.6604e-04, 6.8596e-04, -4.7613e-04, 5.3485e-04, -2.0655e-04, 2.7164e-05),
    5: (-1.0, -1.0862e-02, -4.2143e-04, -3.7444e-04, 2.2237e-04, -3.5399e-05, -9.5513e-06, 2.5663e-06),
    6: (-9.421, -7.6296e-03, 3.4948e-03, -1.2514e-03, 7.4292e-05, 2.4241e-05, 2.5428e-07, -7.7954e-07),
    7: (-5.2944, 6.2673e-04, 2.2152e-03, -9.8051e-04, 1.2074e-04, -3.7754e-07, 1.7342e-06, -5.4395e-07),
    8: (-11.423, -7.349e-03, 1.4485e-03, -4.3137e-03, 3.175e-03, -1.1899e-03, 2.1266e-04, -1.4022e-05),
    9: (-1.0, -1.7707e-02, 1.1107e-02, -8.7211e-03, 3.1868e-03, -6.1955e-04, 5.7846e-05, -1.5544e-06),
    10: (-38.457, -4.9946e-02, 3.4639e-02, -1.5695e-02, 4.3692e-03, -6.8187e-04, 5.536e-05, -1.8342e-06),
    11: (-14.25, -3.9601e-02, 1.9045e-02, -5.8228e-03, 1.1022e-03, -1.1549e-04, 6.142e-06, -1.3048e-07),
    12: (1.3521, -9.661e-03, 4.7891e-03, -1.7695e-03, 3.1489e-04, -3.4617e-05, 2.1157e-06, -5.2766e-08),
    13: (-1.0, 1.5399e-02, -2.9202e-03, 2.2557e-04, -2.6354e-05, 2.4659e-06, -9.8966e-08, 1.1658e-09),
    14: (-0.13244, 2.0832e-03, -3.3972e-03, 4.0875e-04, -7.5748e-05, 9.0199e-06, -4.7132e-07, 8.7344e-09),
    15: (-20.0, 1.9559e-02, -4.677e-03, 2.7721e-04, -8.0109e-07, -3.6823e-07, 7.7865e-09, 1.3818e-11),
    16: (-12.869, -2.3271e-02, -1.2737e-03, 4.935e-04, -4.0045e-05, 1.5358e-06, -2.9129e-08, 2.1878e-10),
    17: (-3.7125, -2.1912e-02, 3.054e-03, -3.4671e-04, 2.5018e-05, -1.0419e-06, 2.2854e-08, -2.041e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-12")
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
