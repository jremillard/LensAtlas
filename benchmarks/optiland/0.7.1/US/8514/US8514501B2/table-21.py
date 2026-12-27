"""US8514501B2/table-21: miniature camera lens, 5 elements, 3.32 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.32 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.32235, 0.503, (1.535, 56.3)),  # 1
    (-5.4986, -0.015, None),
    (INF, 0.121, None),  # 3: stop
    (-2.50777, 0.24, (1.65, 21.4)),
    (-28.9687, 0.358, None),  # 5
    (17.9297, 0.268, (1.543, 56.5)),
    (10.4183, 0.288, None),
    (-1.93873, 0.623, (1.535, 56.3)),
    (-0.79278, 0.176, None),
    (46.0111, 0.399, (1.535, 56.3)),  # 10
    (0.91831, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.21187, 4.10007e-01, -7.58918e-01, 1.27441e+00, -1.78036e+00, 2.98998e-01, 1.89325e-01, 0.0),
    2: (-0.00000000000000088735, -8.50794e-02, 5.71827e-02, -5.64226e-01, 7.4142e-01, -2.4912e+00, 1.41639e+00, 0.0),
    4: (-1.76278, 6.02499e-02, 3.37999e-01, -6.14615e-01, -1.87363e+00, 5.14231e+00, -4.51671e+00, 0.0),
    5: (-30.0, 4.09424e-02, 2.60081e-01, 5.92628e-02, -2.29198e+00, 2.9154e+00, 0.0, 0.0),
    6: (-30.0, -5.93832e-01, 9.72833e-01, -4.41815e+00, 1.05149e+01, -9.84272e+00, -1.14527e+00, 0.0),
    7: (-9.87308, -4.74823e-01, 9.14061e-01, -3.39494e+00, 7.93534e+00, -9.73312e+00, 6.66143e+00, -2.11102e+00),
    8: (-12.7617, -2.98575e-01, 3.92768e-01, -1.22136e+00, 1.57501e+00, -3.97726e-01, -1.69317e-01, 0.0),
    9: (-3.91237, -3.42089e-01, 4.23702e-01, -5.88868e-01, 4.26746e-01, -8.87733e-02, -4.56303e-03, 0.0),
    10: (-30.0, -3.38213e-01, 1.58602e-01, -1.99819e-02, -3.57046e-02, 2.54819e-02, 0.0, 0.0),
    11: (-6.59885, -2.17684e-01, 1.5707e-01, -8.90014e-02, 3.06607e-02, -6.0376e-03, 5.18027e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514501B2/table-21")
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
