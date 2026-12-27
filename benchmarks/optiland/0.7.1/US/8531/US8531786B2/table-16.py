"""US8531786B2/table-16: miniature camera lens, 5 elements, 2.72 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.72 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.1818, 0.423, (1.535, 56.3)),  # 1
    (-1.43877, -0.06, None),
    (INF, 0.357, None),  # 3: stop
    (-12.5, 0.265, (1.65, 21.4)),
    (2.46784, 0.205, None),  # 5
    (2.86795, 0.43, (1.535, 56.3)),
    (10.0, 0.311, None),
    (-3.0812, 0.723, (1.535, 56.3)),
    (-0.74219, 0.191, None),
    (1.86476, 0.358, (1.535, 56.3)),  # 10
    (0.61586, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.288, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (50.0, -1.83589e-01, -1.27966e-01, -1.10772e-01, -3.2881e-01, 1.03972e+00, -1.97349e+00),
    2: (-2.62383, -1.2334e-01, -1.50107e-01, -2.12846e-01, 3.91032e-01, 2.80533e-01, -1.04942e+00),
    4: (3.0, 1.06835e-01, -3.45678e-01, 3.27273e-01, 3.63783e-01, -2.32682e+00, 2.63146e+00),
    5: (-8.44258, 7.45311e-03, -8.76993e-02, 1.20798e-01, -2.1283e-01, 6.70465e-02, 7.92465e-02),
    6: (-20.0, -1.10394e-01, -5.61671e-02, 2.56874e-01, -2.70683e-01, 1.05955e-01, 0.0),
    7: (-3.43437, -1.33788e-01, -7.57646e-02, 1.36176e-01, -8.85539e-02, 2.6134e-02, 0.0),
    8: (4.35456, 5.94254e-02, 6.96701e-02, -2.16913e-01, 3.05901e-01, -1.70856e-01, 3.59974e-02),
    9: (-3.2921, -1.29128e-01, 1.34875e-01, -1.08603e-01, 7.38133e-02, -1.55639e-02, 6.35119e-04),
    10: (-1.0, -1.66421e-01, -6.47463e-03, 2.19366e-02, -7.0372e-03, -1.35853e-03, 7.08554e-04),
    11: (-3.22044, -1.06229e-01, 4.01588e-02, -1.25954e-02, 2.01455e-03, -1.6017e-04, 1.40774e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8531786B2/table-16")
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
