"""US9606328B2/embodiment-6: wide-angle lens, 7 elements, 3.49 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.49 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.525, 0.241, (1.661, 20.4)),  # 1
    (13.525, 0.167, None),
    (INF, -0.067, None),  # 3: stop
    (2.463, 0.417, (1.544, 55.9)),
    (-22.649, 0.05, None),  # 5
    (4.682, 0.24, (1.661, 20.4)),
    (3.008, 0.393, None),
    (-22.037, 0.789, (1.544, 55.9)),
    (-4.923, 0.192, None),
    (-1.755, 0.3, (1.661, 20.4)),  # 10
    (-3.469, 0.035, None),
    (1.78, 0.701, (1.544, 55.9)),
    (7.242, 0.547, None),
    (1.2, 0.45, (1.544, 55.9)),
    (0.846, 0.64, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.159, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-42.88, -3.1445e-02, 3.9708e-02, -1.7702e-02, 4.4459e-03, 8.43e-03, -4.2081e-03, 0.0),
    2: (-90.0, -9.123e-02, 1.3834e-01, -1.1591e-02, -1.7441e-01, 2.4007e-01, -9.3551e-02, 0.0),
    4: (-7.7548, -7.8298e-02, 1.356e-01, -1.7813e-01, -1.6113e-01, 6.2641e-01, -4.8852e-01, 0.0),
    5: (90.0, -8.0734e-02, -6.3416e-02, 9.5772e-02, -1.5921e-01, 1.4276e-01, -8.6828e-02, 0.0),
    6: (16.158, -3.036e-02, -1.3646e-02, 9.9323e-03, -3.3447e-02, 2.4604e-02, -1.6363e-02, 0.0),
    7: (-1.1018, 9.8558e-03, -9.2021e-03, 1.749e-03, -8.89e-03, 7.4777e-06, 0.0, 0.0),
    8: (-58.961, -7.2382e-02, -7.7064e-03, -2.2342e-02, -1.519e-02, 1.5444e-02, 0.0, 0.0),
    9: (9.1812, -1.9008e-01, 7.0863e-02, 1.5924e-02, -3.4754e-02, 2.5296e-02, -1.3518e-02, 2.7418e-03),
    10: (0.53747, -1.9274e-01, 3.369e-01, -1.7979e-01, 7.7186e-02, -2.8147e-02, 5.5859e-03, 0.0),
    11: (0.50154, -2.3342e-01, 3.001e-01, -1.8878e-01, 7.7136e-02, -1.8016e-02, 1.741e-03, 0.0),
    12: (-8.3116, 5.8493e-02, -3.7783e-02, 8.3286e-03, -1.3206e-03, 1.6647e-04, -9.6327e-06, 0.0),
    13: (2.0977, 1.1209e-01, -6.6964e-02, 1.7636e-02, -2.686e-03, 2.2066e-04, -7.4066e-06, 0.0),
    14: (-2.927, -1.9398e-01, 6.1841e-02, -1.2238e-02, 1.6929e-03, -1.503e-04, 7.4534e-06, -1.5528e-07),
    15: (-2.5786, -1.2869e-01, 5.2819e-02, -1.4481e-02, 2.3219e-03, -2.0874e-04, 9.8173e-06, -1.887e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606328B2/embodiment-6")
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
