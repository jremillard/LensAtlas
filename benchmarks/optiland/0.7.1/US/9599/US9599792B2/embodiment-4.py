"""US9599792B2/embodiment-4: miniature camera lens, 6 elements, 3.218 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.218 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1153, None),  # 1: stop
    (1.9738, 0.3579, (1.565, 58)),
    (4.7567, 0.3462, None),
    (-13.6369, 0.4088, (1.565, 58)),
    (-3.8601, 0.1467, None),  # 5
    (-63.4776, 0.2805, (1.65, 21.4)),
    (-32.1708, 0.1825, None),
    (-1.5674, 0.7133, (1.565, 58)),
    (-1.877, 0.05, None),
    (-46.0136, 0.8931, (1.565, 58)),  # 10
    (-0.8905, 0.05, None),
    (9.5503, 0.4772, (1.583, 30.2)),
    (0.6935, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.3069, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.870853, 9.19791e-02, -3.98488e-02, -6.29274e-03, -3.49133e-02, 0.0, 0.0),
    3: (-20.74361, 6.6072e-03, -8.37284e-02, 8.26826e-02, -1.74154e-01, 0.0, 0.0),
    4: (50.0, -6.79937e-02, -8.89973e-02, 5.29845e-02, -1.12239e-01, 0.0, 0.0),
    5: (7.452931, -1.32768e-01, 5.32721e-02, -1.0768e-01, 4.28915e-02, 0.0, 0.0),
    6: (50.0, -2.22686e-01, -8.4405e-03, -8.88121e-02, -1.70382e-03, 0.0, 0.0),
    7: (50.0, -6.16003e-02, -2.64727e-02, -8.50593e-03, 1.1632e-02, 0.0, 0.0),
    8: (-2.602814, 4.46219e-02, 4.16821e-03, 3.30289e-04, -7.87274e-04, 2.32477e-05, 5.99279e-05),
    9: (-1.542815, -4.1489e-02, 6.62048e-03, -1.12298e-03, -1.94574e-04, 0.0, 0.0),
    10: (50.0, -3.5443e-02, 1.62186e-02, -3.60123e-03, -9.70983e-04, 4.16668e-05, -4.47434e-06),
    11: (-5.580298, -8.67806e-03, -4.61339e-03, 1.28808e-04, 9.25381e-05, 0.0, 0.0),
    12: (-47.087275, -5.23503e-02, -5.03832e-03, -6.55594e-03, 2.70248e-03, 6.90199e-05, -8.55074e-05),
    13: (-4.805424, -3.10136e-02, 2.86219e-03, -1.05944e-04, -1.01905e-05, 6.94176e-07, -3.12665e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9599792B2/embodiment-4")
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
