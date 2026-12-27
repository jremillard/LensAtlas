"""US8922909B2/embodiment-8: miniature camera lens, 5 elements, 3.87 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.259, None),  # 1: stop
    (1.617, 0.559, (1.535, 55.7)),
    (226.988, 0.107, None),
    (3.681, 0.23, (1.65, 21.4)),
    (1.735, 0.328, None),  # 5
    (-16.403, 0.48, (1.53, 55.8)),
    (-2.449, 0.34, None),
    (-0.636, 0.23, (1.543, 56.5)),
    (-1.168, 0.099, None),
    (1.389, 1.432, (1.53, 55.8)),  # 10
    (2.366, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.88082, -1.5535e-02, -1.1634e-02, 2.266e-02, -9.9282e-02, 2.0936e-01, -2.2924e-01, 7.1675e-02),
    3: (-7.5, 1.1586e-02, 2.9889e-03, 9.0217e-02, -2.8496e-01, 2.7221e-01, -2.2455e-01, 7.2529e-02),
    4: (-49.085, -1.7296e-02, 3.3097e-02, -6.5563e-02, -4.4848e-02, -5.5306e-02, 2.0189e-02, 3.5168e-03),
    5: (-9.0858, 6.8448e-02, 1.4822e-02, -3.6757e-01, 1.4964e+00, -2.9482e+00, 2.692e+00, -9.1651e-01),
    6: (5.0, -7.2397e-02, -1.1351e-02, -3.3709e-04, -6.6748e-03, -3.5522e-02, 3.0035e-01, -1.9621e-01),
    7: (3.3809, 2.3011e-02, -1.5023e-01, 4.4313e-01, -6.9205e-01, 6.3297e-01, -2.2842e-01, 2.7817e-02),
    8: (-3.9779, -1.9799e-01, 2.4576e-01, -4.7164e-02, -3.2774e-02, 8.5599e-03, 2.4764e-02, -1.6562e-02),
    9: (-0.70568, 7.9182e-02, 1.911e-02, 3.296e-02, -4.5132e-03, -5.4231e-03, -1.5136e-03, 7.8275e-04),
    10: (-18.711, -1.1917e-01, 5.9979e-02, -3.0297e-02, 1.0395e-02, -1.6425e-03, 7.5671e-05, 2.505e-06),
    11: (-7.675, -4.7231e-02, 1.3998e-02, -4.3665e-03, 5.6352e-04, 9.8797e-06, -1.104e-05, 8.8446e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-8")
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
