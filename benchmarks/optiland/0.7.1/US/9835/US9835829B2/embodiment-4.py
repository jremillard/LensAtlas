"""US9835829B2/embodiment-4: miniature camera lens, 5 elements, 0.854 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.854 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.69581, 8.0, (1.565, 58)),  # 1
    (4.3543, 17.07889, None),
    (49.68607, 1.425896, (1.565, 58)),
    (8.07054, 12.41534, None),
    (INF, -0.33949, None),  # 5: stop
    (3.37181, 1.957908, (1.565, 58)),
    (-5.09692, 0.841654, None),
    (-11.6907, 0.402838, (1.65, 21.4)),
    (2.55551, 0.113596, None),
    (4.51333, 1.251703, (1.565, 58)),  # 10
    (-3.67781, 0.8, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.597782, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.440261, -2.42256e-04, 4.64768e-06, 4.19833e-09, 2.40979e-14, -7.06167e-13, -8.98687e-15),
    2: (-0.882584, 3.88845e-06, -1.05379e-06, -3.90435e-10, -1.01661e-11, 1.79656e-12, -1.23863e-14),
    3: (15.474721, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.329643, 1.92207e-04, -6.11009e-06, 1.42111e-06, -1.7865e-08, 4.24081e-20, -7.48428e-21),
    6: (-1.777957, 4.06841e-03, -6.79747e-04, 1.97809e-04, -5.44745e-05, -1.78608e-19, 4.70503e-23),
    7: (2.84218, 1.4342e-02, -3.36527e-03, 6.43266e-04, -8.50804e-05, -5.82874e-19, 2.45073e-21),
    8: (29.118433, -2.15386e-02, 3.13942e-03, 5.66152e-04, -1.58101e-04, -1.58113e-18, 3.6732e-20),
    9: (-4.78026, -5.30632e-03, 4.56969e-04, 3.87991e-04, -6.66387e-05, 6.71158e-20, 2.3416e-20),
    10: (1.642938, -3.20956e-04, -6.60907e-04, 1.77597e-04, -8.89048e-06, 2.17312e-19, -5.61147e-20),
    11: (-0.452729, 6.98376e-03, 2.50386e-03, 8.07165e-05, 2.31349e-06, 2.15148e-18, 1.28473e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835829B2/embodiment-4")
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
