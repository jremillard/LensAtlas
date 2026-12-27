"""US9435985B2/embodiment-3: wide-angle lens, 5 elements, 2.4 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.4 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 0.661, (1.608, 25.7)),  # 1
    (-13.427, 0.568, None),
    (INF, 0.028, None),  # 3: stop
    (15.87, 0.552, (1.542, 62.9)),
    (-1.478, 0.247, None),  # 5
    (-1.496, 0.342, (1.633, 23.4)),
    (-27.307, 0.05, None),
    (-5.96, 1.017, (1.535, 55.7)),
    (-0.77, 0.131, None),
    (1.838, 0.503, (1.535, 55.7)),  # 10
    (0.674, 0.55, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.451, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-66.43, 3.268e-02, -9.9201e-03, 7.6963e-03, -3.4114e-03, 8.2781e-04, -7.0404e-05, 0.0),
    2: (-90.0, 6.7059e-02, -3.5178e-02, 4.3924e-02, -4.0751e-02, 2.186e-02, -4.3369e-03, 0.0),
    4: (4.4528, -2.1017e-01, 1.7761e+00, -2.2145e+01, 1.0047e+02, -1.7428e+02, 0.0, 0.0),
    5: (3.1822, -1.5238e-01, -5.3686e-01, 2.2128e+00, -3.7092e+00, 2.8901e+00, 0.0, 0.0),
    6: (-0.8902, -5.8746e-01, -4.2931e-01, 2.2373e+00, -1.6856e+00, 4.9325e-02, 0.0, 0.0),
    7: (59.808, -2.1952e-01, -3.1841e-01, 1.0182e+00, -9.1777e-01, 2.7561e-01, 0.0, 0.0),
    8: (26.236, 6.6256e-02, -5.0462e-01, 1.1342e+00, -1.393e+00, 1.0968e+00, -5.4549e-01, 1.2765e-01),
    9: (-1.8376, -7.321e-02, 3.9319e-02, 9.4781e-03, -4.5693e-02, 4.352e-02, -1.1e-02, 0.0),
    10: (-24.652, -2.6662e-02, -4.5712e-02, 3.5161e-02, -1.2052e-02, 2.286e-03, -2.2714e-04, 9.1382e-06),
    11: (-3.7034, -8.0456e-02, 2.8672e-02, -8.195e-03, 1.2779e-03, -7.29e-05, -4.0978e-06, 4.9722e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-3")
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
