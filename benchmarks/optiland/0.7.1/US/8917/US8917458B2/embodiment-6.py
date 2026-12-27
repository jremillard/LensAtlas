"""US8917458B2/embodiment-6: miniature camera lens, 5 elements, 2.9 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.9 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.029, None),  # 1: stop
    (1.91807, 0.477, (1.544, 55.9)),
    (-37.5879, 0.225, None),
    (-7.7671, 0.275, (1.634, 23.8)),
    (2.85986, 0.162, None),  # 5
    (2.75586, 0.458, (1.544, 55.9)),
    (4.5047, 0.196, None),
    (3.4511, 0.618, (1.544, 55.9)),
    (-1.19262, 0.293, None),
    (2.58794, 0.295, (1.544, 55.9)),  # 10
    (0.71798, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.7664, 1.91786e-01, -2.80271e-01, 3.11197e-01, -3.41593e-01, -9.42319e-02, -1.65949e-02),
    3: (-1.0, -1.07707e-01, -1.73126e-01, 1.35502e-01, -3.29301e-01, -5.79924e-03, -6.6585e-02),
    4: (-1.0, -3.48309e-01, -3.70807e-02, 3.99993e-02, -6.3587e-01, 8.66233e-01, -2.28404e-01),
    5: (-28.137, -1.41852e-01, -9.71645e-02, 2.38851e-01, -4.75256e-01, 3.62136e-01, -6.86556e-02),
    6: (2.57234, -1.76287e-01, -5.1928e-02, 2.26809e-01, -4.15536e-01, 2.4641e-01, -2.17404e-02),
    7: (-20.0, -2.75707e-01, -6.05009e-02, 1.37693e-01, -6.95284e-02, 3.81672e-02, -6.26562e-04),
    8: (0.108959, -5.37759e-02, 2.12714e-02, -2.15404e-01, 3.11459e-01, -1.67809e-01, 3.15711e-02),
    9: (-6.89774, 6.67288e-02, 1.28171e-01, -1.36065e-01, 6.20436e-02, -1.73632e-02, 2.4815e-03),
    10: (-1.0, -2.61708e-01, 5.2108e-02, 3.59e-02, -1.57515e-02, -3.74e-03, 1.79581e-03),
    11: (-3.46622, -1.63329e-01, 7.3296e-02, -2.13706e-02, 2.99309e-03, -3.01879e-04, 3.22867e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-6")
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
