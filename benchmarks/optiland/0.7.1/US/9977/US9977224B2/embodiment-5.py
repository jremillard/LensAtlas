"""US9977224B2/embodiment-5: miniature camera lens, 6 elements, 5.65 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.65 / 1.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.377, 1.8, (1.535, 55.8)),  # 1
    (28.626, 0.177, None),
    (INF, 0.03, None),  # 3: stop
    (41.858, 0.224, (1.671, 19.5)),
    (4.264, 0.035, None),  # 5
    (2.237, 0.644, (1.535, 55.8)),
    (3.896, 0.898, None),
    (36.304, 0.526, (1.639, 23.3)),
    (-3.001, 0.062, None),
    (-2.049, 0.511, (1.583, 30.2)),  # 10
    (-8.068, 0.114, None),
    (-4.222, 1.2, (1.671, 19.5)),
    (-47.393, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.141, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.585, 1.1716e-02, -7.1348e-04, 5.9164e-04, -2.0114e-04, 1.7417e-05, 0.0, 0.0),
    2: (-73.74, 5.6895e-02, -5.3784e-02, 2.003e-02, -3.5383e-03, 2.5297e-04, 0.0, 0.0),
    4: (83.184, 2.281e-01, -2.2103e-01, 9.5793e-02, -1.8658e-02, 1.3678e-03, 0.0, 0.0),
    5: (-42.379, 3.1929e-01, -2.3767e-01, 2.2638e-02, 3.9283e-02, -1.0098e-02, 0.0, 0.0),
    6: (-16.674, 1.8067e-01, -6.3121e-02, -8.3196e-02, 7.3251e-02, -1.5041e-02, 0.0, 0.0),
    7: (-29.76, 1.1653e-02, 2.097e-02, -4.4024e-02, 2.7872e-02, -6.4336e-03, 0.0, 0.0),
    8: (90.0, -9.5138e-02, 6.9922e-02, -1.7684e-01, 1.5184e-01, -8.3536e-02, 2.0125e-02, 0.0),
    9: (-34.846, -2.8633e-01, 3.0931e-01, -3.3203e-01, 2.5185e-01, -1.1356e-01, 2.1278e-02, 0.0),
    10: (-2.6705, -1.5988e-01, 2.2633e-01, -2.2692e-01, 1.7295e-01, -7.7909e-02, 1.3664e-02, 0.0),
    11: (-90.0, -4.9285e-03, 4.5999e-04, 4.2778e-03, -6.3621e-03, 2.1422e-03, -2.3631e-04, 0.0),
    12: (-51.597, -3.6395e-02, -2.0507e-02, 4.9511e-02, -3.4252e-02, 1.169e-02, -1.9838e-03, 1.3266e-04),
    13: (-90.0, 2.3917e-02, -3.431e-02, 1.7811e-02, -5.5074e-03, 1.011e-03, -9.9728e-05, 4.0119e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977224B2/embodiment-5")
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
