"""US9864171B2/embodiment-7: miniature camera lens, 5 elements, 6.97 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.97 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.67, 1.521, (1.544, 55.9)),  # 1
    (23.142, 0.05, None),
    (INF, 0.1, None),  # 3: stop
    (-97.929, 0.231, (1.64, 23.3)),
    (2.161, 0.286, None),  # 5
    (4.917, 0.8, (1.535, 55.7)),
    (5.571, 0.7, None),
    (-57.71, 0.446, (1.535, 55.7)),
    (3.672, 0.073, None),
    (9.922, 0.581, (1.64, 23.3)),  # 10
    (-6.796, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.17728, 3.455e-03, 1.8041e-03, 1.4222e-03, -8.2817e-04, 5.4115e-04, 0.0, 0.0),
    2: (13.746, -9.9364e-02, 2.232e-01, -2.1889e-01, 9.9845e-02, -1.1133e-02, -6.6059e-03, 0.0),
    4: (90.0, -3.1845e-01, 8.9935e-01, -1.2877e+00, 9.8683e-01, -3.7286e-01, 4.081e-02, 0.0),
    5: (0.27404, -2.7003e-01, 9.3668e-01, -1.4117e+00, 1.2618e+00, -4.6116e-01, 0.0, 0.0),
    6: (9.7444, -9.3589e-02, 3.167e-02, 2.687e-01, -5.9912e-01, 6.0909e-01, -2.3486e-01, 0.0),
    7: (22.116, -5.4735e-02, 1.1496e-02, 4.0202e-02, -9.6527e-02, 1.1686e-01, -5.2786e-02, 0.0),
    8: (66.0, -1.066e-01, -4.6752e-02, 6.4191e-02, -5.3902e-03, -2.2566e-03, 5.1144e-04, -6.9635e-04),
    9: (2.0571, -1.3321e-01, 7.5452e-03, 4.1849e-02, -2.9766e-02, 1.0275e-02, -1.6226e-03, 4.1355e-05),
    10: (-53.61, -8.2571e-02, 9.478e-02, -4.8627e-02, 1.3062e-02, -2.0061e-03, 2.2758e-04, -3.8893e-05),
    11: (-40.373, -7.1023e-02, 5.6295e-02, -2.1425e-02, 3.8654e-03, -2.9654e-04, -1.8472e-05, -2.4116e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-7")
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
