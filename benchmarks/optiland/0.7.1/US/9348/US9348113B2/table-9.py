"""US9348113B2/table-9: miniature camera lens, 7 elements, 4.591 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.591 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.33584, None),  # 1: stop
    (2.03058, 0.590857, (1.565, 58)),
    (20.4411, 0.095186, None),
    (7.2165, 0.23, (1.607, 26.6)),
    (2.2629, 0.203986, None),  # 5
    (-25.8857, 0.366806, (1.565, 58)),
    (-3.6578, 0.05, None),
    (4.82993, 0.23, (1.583, 30.2)),
    (4.65281, 0.05, None),
    (4.07572, 0.2, (1.607, 26.6)),  # 10
    (3.34669, 0.787677, None),
    (-26.3844, 0.673693, (1.565, 58)),
    (-3.02569, 0.986435, None),
    (-2.52419, 0.477982, (1.514, 56.8)),
    (4.97372, 0.2, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.168846, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.191857, 6.14386e-03, -3.31769e-03, 8.88009e-03, -3.39721e-03, 0.0, 0.0),
    3: (25.98754, 2.32915e-02, -1.52625e-02, 1.70942e-02, -1.0392e-02, 0.0, 0.0),
    4: (-50.0, -2.49806e-02, -7.01466e-03, 4.64711e-03, -3.1246e-03, 0.0, 0.0),
    5: (-4.999511, 4.00683e-03, -3.20652e-05, -3.92503e-03, 2.24376e-03, 0.0, 0.0),
    6: (-50.0, 3.95467e-02, 2.0334e-02, 7.6577e-03, -3.18162e-03, 0.0, 0.0),
    7: (-9.392737, 2.109e-02, 2.4308e-02, 9.32984e-03, 1.06022e-03, 0.0, 0.0),
    8: (-42.359197, -1.42368e-02, 1.78401e-04, 5.05797e-04, 7.36701e-04, 0.0, 0.0),
    9: (-47.139839, -2.47822e-02, -4.09121e-03, 1.29767e-03, 1.83292e-03, 1.13272e-04, -5.84875e-05),
    10: (-0.966022, -3.22998e-03, -1.22303e-03, -5.29555e-04, 8.63712e-05, 0.0, 0.0),
    11: (-0.488959, -2.50181e-03, -4.37624e-04, -5.19599e-04, -7.53064e-05, 2.62827e-05, -7.6211e-06),
    12: (50.0, -1.24457e-03, -3.09245e-03, -2.50603e-04, 2.5838e-05, -8.54214e-07, -5.71425e-06),
    13: (-5.337175, -8.76726e-03, -1.0282e-03, 9.21696e-05, 3.49235e-05, 4.63569e-06, -1.72555e-06),
    14: (-0.340205, -2.93139e-02, 4.22896e-03, 2.59804e-04, 1.81189e-05, -4.73923e-06, -4.15107e-08),
    15: (-50.0, -1.46251e-02, 5.73622e-04, -1.46156e-04, 1.04247e-05, 8.1657e-07, -1.4218e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348113B2/table-9")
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
