"""US9829679B2/embodiment-2: miniature camera lens, 6 elements, 5.908 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.908 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (9.143553232, 1.3, (1.544, 55.96)),
    (-14.21076953, 0.0, None),
    (INF, 0.139, None),
    (3.883506563, 0.35, (1.642, 22.46)),  # 5
    (2.542254587, 0.353, None),
    (5.159333964, 1.353, (1.544, 55.96)),
    (-83.45532538, 0.635, None),
    (-2.462872853, 1.134, (1.544, 55.96)),
    (-3.033307768, 0.05, None),  # 10
    (3.577324374, 0.475, (1.584, 29.88)),
    (-3.598676562, 0.221, None),
    (-11.83009685, 0.888, (1.642, 22.46)),
    (2.240756706, 0.822, None),
    (INF, 0.0, (1.517, 64.13)),  # 15
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (14.52658, -8.681658e-03, 1.845993e-03, -3.879186e-03, 2.514534e-03, -9.737351e-04, 1.992789e-04, -1.728027e-05),
    3: (-38.52184, -2.322803e-02, 5.292353e-03, -3.181164e-03, 1.039589e-03, -1.71439e-04, 9.461547e-06, 1.469456e-07),
    5: (0.5279, -5.555401e-02, 1.721085e-02, -1.088565e-02, 4.5646e-03, -1.167692e-03, 1.635703e-04, -1.00317e-05),
    6: (-1.07410723, -5.570676e-02, 1.669248e-02, -8.449983e-03, 2.80524e-03, -5.944786e-04, 7.06547e-05, -3.55015e-06),
    7: (-31.11631, 1.18701e-02, -9.782588e-03, 4.653639e-03, -1.872456e-03, 4.062466e-04, -4.122732e-05, 1.574765e-06),
    8: (11.5609, 3.225975e-03, -2.993131e-03, 1.278821e-03, -2.891801e-04, 2.589864e-05, -1.450377e-06, 8.2134e-08),
    9: (-2.668609, 2.996025e-02, -1.098785e-02, 3.071191e-03, -2.038341e-04, -6.05317e-05, 1.056778e-05, -4.639078e-07),
    10: (-8.348841, -8.888258e-02, 4.0899e-02, -1.24513e-02, 2.447856e-03, -2.857855e-04, 1.78284e-05, -4.42035e-07),
    11: (-0.9092762, -2.278858e-02, 1.306249e-02, -5.96051e-03, 1.295678e-03, -1.605984e-04, 1.056885e-05, -2.818643e-07),
    12: (-1.4061189, 1.621268e-01, -5.933169e-02, 1.308211e-02, -1.836109e-03, 1.564065e-04, -7.376597e-06, 1.483678e-07),
    13: (-4.865251, 8.553415e-02, -3.784335e-02, 9.288865e-03, -1.340037e-03, 1.123122e-04, -5.087019e-06, 9.627554e-08),
    14: (-4.12362, -1.35254e-02, 1.472329e-03, -9.720593e-05, 3.150477e-06, -1.463134e-08, -2.91772e-09, 7.864e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9829679B2/embodiment-2")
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
