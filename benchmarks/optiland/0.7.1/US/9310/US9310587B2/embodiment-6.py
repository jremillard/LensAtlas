"""US9310587B2/embodiment-6: miniature camera lens, 5 elements, 3.51 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.51 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (-351.825, 0.519, (1.544, 55.9)),
    (-1.44, 0.102, None),
    (-35.286, 0.222, (1.639, 23.5)),
    (2.382, 0.346, None),  # 5
    (3.24, 0.651, (1.544, 55.9)),
    (82.645, 0.455, None),
    (-0.737, 0.25, (1.614, 25.6)),
    (-1.005, 0.148, None),
    (1.322, 1.091, (1.544, 55.9)),  # 10
    (1.574, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -1.2468e-01, -9.0206e-03, -1.5778e-01, 1.8342e-01, -2.4943e-02, -7.2963e-02, -1.7997e-01),
    3: (-11.246, -1.4243e-01, -4.7565e-02, 4.0396e-02, -6.485e-02, -3.0737e-01, 8.6609e-01, -5.784e-01),
    4: (20.0, 2.5951e-01, -6.5383e-01, 9.9627e-01, -1.2661e+00, 1.1034e+00, -5.1044e-01, 8.3011e-02),
    5: (-25.218, 6.8641e-02, -1.3279e-01, -1.2853e-02, -1.4843e-02, 1.1292e-01, -9.8784e-02, 2.6846e-02),
    6: (-6.7327, -9.6701e-02, 1.4158e-01, -2.5834e-01, 3.7952e-01, -4.0245e-01, 2.124e-01, -4.0513e-02),
    7: (-20.315, -9.4897e-02, 1.3985e-01, -1.6556e-01, 9.413e-02, -2.232e-02, -7.404e-03, 4.1603e-03),
    8: (-2.0463, 3.6497e-01, -4.6503e-01, 5.2258e-01, -4.284e-01, 2.2465e-01, -6.693e-02, 8.4286e-03),
    9: (-1.6826, 2.3092e-01, -1.8365e-01, 1.4736e-01, -6.9398e-02, 1.8514e-02, -2.422e-03, 5.2538e-05),
    10: (-4.0224, -6.4741e-02, 2.1143e-02, -1.8834e-02, 1.2105e-02, -4.3218e-03, 7.8758e-04, -5.6408e-05),
    11: (-3.0556, -3.4665e-02, -2.4744e-03, 4.6146e-03, -1.5476e-03, 2.563e-04, -2.2056e-05, 7.7834e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9310587B2/embodiment-6")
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
