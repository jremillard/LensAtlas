"""US9235032B1/embodiment-1: miniature camera lens, 6 elements, 4.44 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.44 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.312, None),  # 1: stop
    (2.014, 0.543, (1.535, 56.3)),
    (37.095, 0.052, None),
    (9.11, 0.26, (1.634, 23.8)),
    (2.874, 0.476, None),  # 5
    (-231.076, 0.697, (1.535, 56.3)),
    (-5.446, 0.46, None),
    (-3.324, 0.853, (1.535, 56.3)),
    (-1.391, 0.07, None),
    (5.63, 0.361, (1.583, 30.2)),  # 10
    (3.003, 0.438, None),
    (-13.351, 0.733, (1.535, 55.7)),
    (2.524, 0.56, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.144, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-1.9368, 4.1179e-02, -5.4508e-03, 1.1242e-02, -3.3443e-03, 6.9696e-05, -3.863e-04, 0.0, 0.0),
    3: (-10.0, -1.1679e-02, 3.6048e-02, -2.0955e-02, 7.404e-04, -4.7596e-04, 0.0, 0.0, 0.0),
    4: (3.0, -4.4564e-02, 8.2701e-02, -8.5929e-02, 6.9317e-02, -4.5271e-02, 1.6509e-02, -2.3444e-03, 0.0),
    5: (-10.078, 2.777e-02, 3.8648e-02, -3.461e-02, 1.7703e-02, 1.7266e-03, -2.6381e-03, 8.0491e-04, 0.0),
    6: (3.0, -4.5648e-02, -1.1339e-02, -1.1417e-02, 1.4699e-03, -2.4351e-03, 2.612e-13, 0.0, 0.0),
    7: (0.80014, -3.8164e-02, -4.6126e-03, -5.1216e-03, 1.7628e-04, 3.6443e-05, -8.6106e-05, 0.0, 0.0),
    8: (1.5345, -1.6418e-02, 2.1712e-03, 4.7769e-03, -6.582e-04, -3.5452e-05, -3.974e-06, 0.0, 0.0),
    9: (-0.68412, 4.595e-02, -2.3202e-02, 1.3787e-02, -2.5963e-03, 1.3827e-04, 8.8223e-07, 0.0, 0.0),
    10: (-7.1679, -3.9282e-02, 4.9429e-03, -1.1426e-03, 8.9514e-06, -3.5075e-06, 2.7375e-06, 0.0, 0.0),
    11: (-20.8, 1.4997e-02, -7.2369e-03, 9.4842e-04, -5.231e-05, 1.3275e-06, -4.0925e-08, 0.0, 0.0),
    12: (3.0, -1.3438e-02, 1.6227e-02, -6.2674e-03, 1.2643e-03, -1.4211e-04, 8.4807e-06, -2.1169e-07, 0.0),
    13: (-3.0276, -4.3903e-02, 1.3799e-02, -3.4336e-03, 5.8363e-04, -6.7588e-05, 5.0038e-06, -2.0845e-07, 3.6334e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235032B1/embodiment-1")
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
