"""US8743478B2/table-4: miniature camera lens, 5 elements, 4.05 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.05 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.194, None),  # 1: stop
    (1.50692, 0.496, (1.544, 55.9)),
    (48.167, 0.114, None),
    (12.7361, 0.25, (1.634, 23.8)),
    (2.76353, 0.49, None),  # 5
    (-1.89175, 0.323, (1.634, 23.8)),
    (-2.88442, 0.097, None),
    (5.2731, 0.477, (1.544, 55.9)),
    (-18.7196, 0.548, None),
    (1.28706, 0.404, (1.544, 55.9)),  # 10
    (1.12668, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.290585, 3.37557e-03, -1.50709e-02, 1.2087e-02, -5.71916e-02, 0.0, 0.0),
    3: (9.96023, -5.04837e-02, 1.96828e-02, -2.39993e-02, -3.33644e-02, 1.23073e-02, 0.0),
    4: (-20.0, -1.20356e-02, 8.29217e-02, -2.65473e-02, -6.80586e-03, 4.80467e-02, 0.0),
    5: (2.49495, 4.51108e-02, 4.24263e-02, 9.10951e-02, -1.65955e-01, 1.6455e-01, 0.0),
    6: (-0.707887, -5.47589e-02, 2.55587e-02, -3.40833e-02, 4.12585e-02, -2.83912e-02, 0.0),
    7: (3.10741, -9.59479e-02, 7.13936e-02, -1.75694e-02, 1.27269e-02, 1.49857e-03, 0.0),
    8: (-7.17143, -5.27367e-02, 9.03915e-03, -9.53755e-04, -6.83563e-04, 3.97972e-04, 0.0),
    9: (-20.0, -4.11369e-03, -6.8516e-03, 8.78711e-04, 2.08012e-04, -6.10219e-05, 0.0),
    10: (-3.88861, -8.40582e-02, 7.75131e-03, 5.42326e-04, -8.36623e-05, 0.0, 0.0),
    11: (-3.41767, -6.99738e-02, 1.19781e-02, -1.74102e-03, 1.8721e-05, 1.98415e-05, -1.05144e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743478B2/table-4")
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
