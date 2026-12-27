"""US10838169B2/embodiment-2: miniature camera lens, 7 elements, 8.499 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.499 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.361, None),  # 1: stop
    (6.447698007, 1.0, (1.544, 56.09)),
    (22.18945545, 0.1, None),
    (3.483665121, 1.0, (1.544, 56.09)),
    (7.954302526, 0.025, None),  # 5
    (5.66931248, 1.0, (1.544, 56.09)),
    (37.20035686, 0.1, None),
    (-8.66067349, 0.716, (1.661, 20.39)),
    (3.60174356, 0.736, None),
    (2.350844049, 0.371, (1.661, 20.39)),  # 10
    (3.097492638, 1.219, None),
    (2.132520879, 0.241, (1.515, 56.55)),
    (2.109859867, 0.923, None),
    (17.78119025, 0.772, (1.661, 20.39)),
    (7.877909093, 0.121, None),  # 15
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.535603, 1.554436e-03, 2.678979e-04, -9.432729e-05, 1.707594e-06),
    3: (-55.53215, -4.563755e-03, -3.506708e-04, 4.19019e-05, -2.955195e-06),
    4: (-5.237161, 1.772811e-02, -4.204303e-03, 1.874538e-04, 9.726853e-06),
    5: (6.325933, 4.430733e-02, -1.85623e-02, 2.496466e-03, -1.261762e-04),
    6: (-4.844017, 2.910324e-02, -1.437141e-02, 2.683052e-03, -1.90922e-04),
    7: (-60.64212, -1.612181e-02, 8.147418e-03, -2.213949e-03, 2.294538e-04),
    8: (-84.15886, 3.128972e-03, 4.925738e-03, -2.395915e-03, 3.116642e-04),
    9: (-1.976129, 2.578747e-03, 5.64901e-03, -3.903506e-03, 6.089203e-04),
    10: (-5.144034, -1.951443e-02, 6.242894e-03, -1.980777e-04, 2.732812e-05),
    11: (-12.0954, -1.433206e-02, 6.090989e-03, 4.844492e-04, 2.865964e-04),
    12: (-6.87832, 2.06384e-02, -2.807821e-02, 8.270586e-03, -7.500485e-04),
    13: (-5.850466, 2.216475e-02, -1.950083e-02, 5.260753e-03, -4.730056e-04),
    14: (-10.73856, -4.455157e-02, 1.956719e-02, -4.609317e-03, 3.642591e-04),
    15: (-25.65493, -5.064972e-02, 1.457645e-02, -2.868019e-03, 1.932998e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838169B2/embodiment-2")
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
