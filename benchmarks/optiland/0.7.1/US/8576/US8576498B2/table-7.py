"""US8576498B2/table-7: miniature camera lens, 5 elements, 4.1 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.1 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.219824, 0.619, (1.535, 56.3)),  # 1
    (-9.98992, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (3.679708, 0.357, (1.634, 23.8)),
    (1.622461, 0.268, None),  # 5
    (-5.04081, 0.807, (1.535, 56.3)),
    (-1.556671, 0.349, None),
    (77.297128, 0.53, (1.607, 26.6)),
    (10.732372, 0.511, None),
    (5.829793, 0.723, (1.535, 56.3)),  # 10
    (1.768374, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.791025, 1.34657e-02, 7.45839e-03, -7.47106e-03, 2.81792e-02, -3.08611e-02, 0.0, 0.0),
    2: (-15.0116, 1.76163e-02, 2.19128e-02, -3.53591e-02, -1.74561e-01, 1.86779e-01, 0.0, 0.0),
    4: (-7.16942, -1.35595e-01, 7.08881e-02, -1.58784e-01, -9.92414e-03, 1.20118e-01, 0.0, 0.0),
    5: (-0.164789, -1.78184e-01, 4.92893e-02, -5.13263e-02, -6.0892e-02, 2.05433e-01, 0.0, 0.0),
    6: (19.8014, -7.40688e-02, -2.79222e-01, 7.5058e-01, -2.12005e+00, 1.61812e+00, 0.0, 0.0),
    7: (-1.26265, -1.31007e-01, -7.18821e-02, 1.7044e-02, 6.40928e-03, -5.28925e-02, 0.0, 0.0),
    8: (991.108, -4.50178e-02, -6.79386e-02, 7.61836e-02, -2.12865e-02, -1.29945e-02, 7.4429e-03, 0.0),
    9: (24.2641, -3.16168e-02, -3.81724e-02, 7.30484e-02, -4.61711e-02, 1.24453e-02, -1.04168e-03, 1.90146e-04),
    10: (-4.58094, -2.36609e-01, 4.0947e-02, 1.58387e-02, -4.42085e-03, -2.56142e-03, -3.45591e-04, 4.9612e-07),
    11: (-6.2267, -1.11104e-01, 3.32119e-02, -6.85371e-03, 4.05067e-04, 4.5424e-05, -1.19253e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576498B2/table-7")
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
