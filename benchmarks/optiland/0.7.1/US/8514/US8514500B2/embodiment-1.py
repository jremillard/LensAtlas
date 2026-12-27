"""US8514500B2/embodiment-1: miniature camera lens, 5 elements, 4.15 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.55802, 0.657, (1.544, 55.9)),
    (-10.1048, 0.05, None),
    (44.374, 0.24, (1.64, 23.3)),
    (3.1127, 0.777, None),  # 5
    (-0.72748, 0.354, (1.544, 55.9)),
    (-0.79521, 0.05, None),
    (2.01288, 0.561, (1.544, 55.9)),
    (1.44328, 0.235, None),
    (43.0293, 0.789, (1.535, 56.3)),  # 10
    (-32.041, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.506, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.11471, 1.75183e-03, 1.21681e-02, -1.01806e-01, -1.84186e-01, 3.50045e-01, -5.24312e-02, -3.39505e-01),
    3: (-44.0057, -1.35597e-01, -4.30252e-02, -6.17697e-02, -1.57537e-04, 9.32697e-02, 7.25932e-02, -2.14505e-01),
    4: (3.0, 1.3525e-02, -1.3243e-02, -3.78488e-02, -3.82448e-02, 3.09394e-01, -5.96524e-02, -1.66406e-01),
    5: (0.376521, 1.35557e-01, 1.66766e-02, 5.13951e-02, -1.43386e-01, 8.95556e-02, 3.46529e-01, -3.21664e-01),
    6: (-2.93935, -4.40073e-01, 3.40186e-01, 7.01881e-02, -7.33176e-02, -3.23799e-01, 7.35538e-01, -5.74162e-01),
    7: (-1.35932, -5.68647e-02, -7.61929e-03, 9.51652e-02, 6.79761e-02, -4.52519e-02, -4.81091e-02, 2.39212e-02),
    8: (-18.8258, -7.91429e-02, 3.16688e-02, -1.14709e-02, 1.22331e-03, 1.95615e-04, -3.3995e-05, 0.0),
    9: (-9.16674, -5.28179e-02, 1.69575e-02, -5.4901e-03, 7.47204e-04, -2.55977e-06, -8.68525e-06, 0.0),
    10: (-70.0, 2.22995e-04, -4.68155e-05, 1.66093e-04, 3.85292e-06, -7.37754e-06, 0.0, 0.0),
    11: (-70.0, -2.37072e-02, 4.25393e-03, -3.55965e-05, -2.58126e-05, -2.41495e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-1")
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
