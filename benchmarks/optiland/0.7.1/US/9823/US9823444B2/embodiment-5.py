"""US9823444B2/embodiment-5: miniature camera lens, 5 elements, 1.968 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.968 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (107.5451, 2.43808, (1.565, 58)),  # 1
    (3.17339, 1.793157, None),
    (16.94447, 1.30691, (1.565, 58)),
    (2.38963, 0.886892, None),
    (4.25739, 6.39623, (1.808088, 25.0505)),  # 5
    (3.97627, 0.177141, None),
    (INF, 0.05, None),  # 7: stop
    (5.32591, 1.177915, (1.565, 58)),
    (-3.78655, 0.05, None),
    (4.04502, 3.080789, (1.565, 58)),  # 10
    (-12.8138, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.864961, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (50.0, -2.28313e-03, -1.55345e-04, -3.91726e-06, -5.26733e-08, 9.22023e-09, -4.34755e-09),
    2: (-0.242721, 1.03367e-04, -3.22202e-05, -2.54393e-06, -2.37618e-07, 1.15223e-09, 2.82389e-09),
    3: (0.9009, 1.67576e-03, 3.84566e-04, -1.22292e-04, -1.11653e-05, 1.38526e-15, 3.30865e-18),
    4: (-0.256841, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.468926, -4.85202e-03, 3.42826e-03, -6.01118e-03, 1.46335e-03, 7.86621e-19, 4.69878e-21),
    9: (0.780005, -4.32724e-03, -2.31286e-03, 8.31799e-04, -7.46501e-04, -2.21631e-18, -2.29935e-20),
    10: (1.813241, -8.3763e-04, -1.89667e-04, -2.29379e-04, 4.00638e-06, 1.2017e-16, 1.19888e-18),
    11: (-48.58631, 6.62766e-03, 1.24279e-03, -2.29052e-05, 2.09621e-05, -8.18231e-17, -1.67951e-18),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823444B2/embodiment-5")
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
