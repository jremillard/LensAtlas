"""US9864165B2/embodiment-6: miniature camera lens, 5 elements, 5.99 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.99 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.483, None),  # 1: stop
    (1.377, 0.716, (1.544, 55.9)),
    (7.321, 0.2, None),
    (9.425, 0.36, (1.65, 21.4)),
    (2.661, 0.405, None),  # 5
    (3.074, 0.39, (1.544, 55.9)),
    (2.222, 0.322, None),
    (-13.629, 0.424, (1.65, 21.4)),
    (-15.109, 0.633, None),
    (-2.673, 1.0, (1.65, 21.4)),  # 10
    (-3.99, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.589, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.2117, 1.4312e-01, -5.6992e-02, 7.7259e-02, -7.3333e-02, 4.058e-02, -7.6642e-03),
    3: (19.927, -1.1009e-01, 2.6849e-01, -4.2289e-01, 4.2527e-01, -2.2932e-01, 4.967e-02),
    4: (77.586, -1.4375e-01, 5.1115e-01, -8.485e-01, 9.481e-01, -6.0561e-01, 1.5162e-01),
    5: (7.3259, -7.4318e-02, 3.2404e-01, -2.0996e-01, 1.7549e-01, -1.6513e-01, 1.6158e-01),
    6: (-38.573, -4.4185e-02, 1.3068e-02, 1.6035e-01, -1.1342e-01, 1.9941e-02, 0.0),
    7: (-9.1776, -1.1625e-01, 3.5027e-02, 7.746e-02, 1.2882e-02, -4.8393e-02, 0.0),
    8: (90.0, -7.0481e-02, -2.1485e-01, 2.5489e-01, -4.4808e-02, -7.1269e-02, 2.2712e-02),
    9: (90.0, 3.4386e-03, -1.2301e-01, 1.9832e-01, -1.2119e-01, 3.3164e-02, -2.4835e-03),
    10: (2.2088, -6.6382e-02, 3.0921e-02, -1.2877e-02, 9.551e-03, -3.6212e-03, 1.4846e-03),
    11: (1.5287, -8.4166e-02, 2.9545e-02, -1.1419e-02, 2.9094e-03, -5.4096e-04, 4.1684e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-6")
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
