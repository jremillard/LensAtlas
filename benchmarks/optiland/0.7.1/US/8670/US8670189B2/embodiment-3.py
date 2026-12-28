"""US8670189B2/embodiment-3: miniature camera lens, 4 elements, 2.77 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.77 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.034, None),  # 1: stop
    (1.43349, 0.416, (1.544, 55.9)),
    (-66.9674, 0.455, None),
    (-1.10785, 0.266, (1.65, 21.4)),
    (-2.34351, 0.188, None),  # 5
    (9.7628, 0.607, (1.544, 55.9)),
    (-1.02425, 0.07, None),
    (1.45531, 0.3, (1.544, 55.9)),
    (0.61067, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.41126, -1.15519e-02, -1.72412e-01, 1.79664e-02, -1.23058e+00, 6.12088e-02, 0.0, 0.0),
    3: (-1.0, -2.13068e-01, -1.97363e-01, -7.10262e-01, 1.02415e+00, -1.26662e+00, 0.0, 0.0),
    4: (-0.14106, -3.52492e-01, 3.0335e-01, 1.29379e+00, 4.04225e-01, -3.11991e+00, 8.49867e-01, 2.02877e+00),
    5: (2.48501, -3.32049e-01, 5.2917e-01, 2.48759e-01, 5.69348e-02, -1.7967e-02, 7.05101e-03, -2.2447e-01),
    6: (-13.5765, 3.75564e-02, -3.07716e-02, -7.381e-03, 2.32895e-03, 4.88634e-03, 3.38168e-03, -1.97695e-03),
    7: (-8.52026, 1.30884e-01, -7.44833e-02, -9.99408e-03, 4.49018e-03, 2.24452e-03, 9.1013e-04, 2.97837e-04),
    8: (-2.44497, -3.39686e-01, 8.39754e-02, 2.27408e-02, -1.80272e-02, -1.07524e-02, -8.12275e-04, 3.46998e-03),
    9: (-4.04033, -2.085e-01, 8.94712e-02, -3.06496e-02, 2.35864e-03, 9.36178e-04, -4.12665e-04, 7.1232e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8670189B2/embodiment-3")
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
