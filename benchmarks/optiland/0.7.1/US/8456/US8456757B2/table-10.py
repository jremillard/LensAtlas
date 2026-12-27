"""US8456757B2/table-10: miniature camera lens, 5 elements, 4.27 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.27 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.258, None),  # 1: stop
    (1.39636, 0.502, (1.544, 55.9)),
    (6.7889, 0.104, None),
    (5.7148, 0.265, (1.634, 23.8)),
    (1.94227, 0.243, None),  # 5
    (3.4034, 0.533, (1.634, 23.8)),
    (3.6341, 0.516, None),
    (-7.7463, 0.807, (1.544, 55.9)),
    (-1.10897, 0.436, None),
    (-1.08521, 0.32, (1.544, 55.9)),  # 10
    (-15.748, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.405618, 3.20888e-02, 3.03468e-02, -1.17877e-02, 7.08788e-02, -6.36927e-02, 3.69486e-02),
    3: (-1.0, -3.47905e-03, 3.72158e-02, 6.70206e-02, -1.77249e-01, 4.1324e-02, -5.88611e-03),
    4: (-120.0, -3.61509e-04, 5.12939e-02, -2.89961e-02, -1.93479e-01, 1.54871e-01, -1.33431e-01),
    5: (-13.3134, 1.64129e-01, -7.06107e-02, 1.6421e-01, -4.66965e-02, -3.01975e-01, 3.37864e-01),
    6: (-36.2559, 3.43242e-02, -9.40946e-02, 9.89286e-02, -2.78582e-02, -2.21727e-02, 1.18685e-02),
    7: (-11.9891, 1.487e-05, -2.37044e-03, -1.3392e-02, 1.36999e-02, -7.66405e-04, -1.65162e-03),
    8: (3.21957, -8.34866e-02, 3.78214e-02, 7.10918e-03, -1.22692e-02, 8.57666e-04, 6.8087e-04),
    9: (-0.775317, 6.25146e-02, -2.43704e-02, 3.50142e-02, -9.29702e-03, -6.94173e-05, 9.34536e-05),
    10: (-1.97376, 9.41241e-02, -3.24026e-02, 7.04661e-03, -7.62283e-04, 1.26112e-05, 2.85286e-06),
    11: (-1.0, 2.02655e-02, -1.8221e-02, 3.93128e-03, -3.5558e-04, -2.34308e-05, 5.02635e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456757B2/table-10")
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
