"""US8786962B2/embodiment-3: miniature camera lens, 5 elements, 3.71 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.71 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (1.63055, 0.56, (1.544, 55.9)),
    (14.0331, 0.249, None),
    (-3.4408, 0.25, (1.64, 23.3)),
    (13.2131, 0.193, None),  # 5
    (3.5898, 0.334, (1.544, 55.9)),
    (-4.9823, 0.467, None),
    (-0.82237, 0.275, (1.64, 23.3)),
    (-0.94633, 0.172, None),
    (2.23044, 0.782, (1.544, 55.9)),  # 10
    (1.48594, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.117813, -7.78884e-03, -5.15337e-03, -1.16683e-01, 2.30406e-01, -2.28241e-01, -2.88318e-02),
    3: (-32.337, -9.58802e-02, 3.539e-02, -2.18448e-01, -6.38196e-02, 2.93819e-01, -1.69545e-01),
    4: (-50.0, -4.0438e-01, 7.05899e-01, -1.27003e+00, 1.26025e+00, -4.62802e-01, 4.03185e-02),
    5: (-1.0, -3.4131e-01, 6.38888e-01, -8.88038e-01, 6.27119e-01, -5.94767e-02, -1.08096e-01),
    6: (-50.0, -2.01871e-01, 1.04822e-01, -1.53514e-01, 1.01972e-01, -1.92765e-01, 7.08013e-02),
    7: (-1.0, -2.00619e-01, 1.80182e-01, -2.55366e-01, 3.45066e-01, -2.76574e-01, 1.03634e-01),
    8: (-1.88659, -1.81232e-01, 1.76064e-01, -5.54239e-02, 1.38352e-01, -9.47342e-02, 1.1051e-02),
    9: (-1.61075, -1.04693e-01, 1.19025e-01, -3.57515e-02, 1.9705e-02, 3.73094e-03, -4.83792e-03),
    10: (-11.2949, -1.26365e-01, 1.50564e-02, 3.99908e-03, -7.31321e-05, -1.56813e-04, 7.66529e-06),
    11: (-4.68888, -1.0254e-01, 3.78592e-02, -1.2214e-02, 2.71373e-03, -3.56499e-04, 2.03009e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8786962B2/embodiment-3")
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
