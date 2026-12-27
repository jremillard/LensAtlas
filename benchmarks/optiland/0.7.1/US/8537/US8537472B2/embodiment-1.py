"""US8537472B2/embodiment-1: miniature camera lens, 5 elements, 4.13 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.13 / 2.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.5359, 0.454, (1.544, 55.9)),  # 1
    (-8.5382, -0.011, None),
    (INF, 0.742, None),  # 3: stop
    (-20.3883, 0.246, (1.64, 23.3)),
    (3.6535, 0.277, None),  # 5
    (3.077, 0.747, (1.544, 55.9)),
    (13.6832, 0.23, None),
    (-4.3858, 1.12, (1.544, 55.9)),
    (-1.11525, 0.101, None),
    (9.0987, 0.892, (1.535, 56.3)),  # 10
    (1.08206, 0.8, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (8.14319, -5.13197e-02, -1.44451e-02, -3.87904e-02, 9.41286e-03, 4.49665e-03, -1.28919e-02),
    2: (-6.52543, -2.96224e-02, -1.89244e-02, -7.93311e-03, -9.92319e-03, -8.76064e-03, 2.17634e-02),
    4: (3.0, 1.10555e-02, -3.77441e-02, 1.50638e-02, 2.43588e-02, -5.09948e-02, 2.57664e-02),
    5: (-5.14878, 9.39636e-03, -1.29684e-02, 1.23944e-02, -1.13876e-02, 1.84527e-03, 1.30879e-03),
    6: (-2.26567, -4.08358e-02, -6.50231e-03, 1.86806e-02, -1.48198e-02, 2.83286e-03, 3.20307e-04),
    7: (1.05428, -2.10164e-02, -2.01299e-02, 1.07679e-02, -3.94186e-03, 6.71628e-04, 0.0),
    8: (4.22021, 2.17536e-02, 1.30547e-02, -2.00094e-02, 1.4911e-02, -4.24022e-03, 4.32667e-04),
    9: (-3.19203, -4.63561e-02, 2.63552e-02, -1.04527e-02, 3.53774e-03, -4.00915e-04, -9.88475e-07),
    10: (3.0, -4.31637e-02, -1.90767e-03, 1.87962e-03, -4.58132e-04, -4.26862e-05, 1.51465e-05),
    11: (-4.52937, -3.30999e-02, 7.20248e-03, -1.22279e-03, 9.3991e-05, -4.52775e-06, 9.91811e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8537472B2/embodiment-1")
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
