"""US9435983B2/embodiment-3: miniature camera lens, 6 elements, 4.16 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.16 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.438, None),  # 1: stop
    (1.814, 0.814, (1.544, 55.9)),
    (23.091, 0.078, None),
    (2.92, 0.25, (1.639, 23.5)),
    (1.655, 0.388, None),  # 5
    (5.341, 0.525, (1.544, 55.9)),
    (-11.392, 0.167, None),
    (-2.097, 0.512, (1.639, 23.5)),
    (-3.719, 0.051, None),
    (2.407, 0.385, (1.544, 55.9)),  # 10
    (3.634, 0.26, None),
    (2.259, 0.607, (1.544, 55.9)),
    (1.493, -0.28, None),
    (INF, 0.75, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.042637, 2.0017e-03, -2.1578e-02, 5.2613e-02, -6.8428e-02, 4.2325e-02, -1.0755e-02, 0.0),
    3: (79.245, -1.5911e-01, 3.8136e-01, -4.9992e-01, 3.7404e-01, -1.5335e-01, 2.5427e-02, 0.0),
    4: (-42.972, -1.68e-01, 4.0431e-01, -5.1115e-01, 3.872e-01, -1.6323e-01, 2.8607e-02, 0.0),
    5: (-15.647, 1.2243e-01, -2.3634e-01, 4.8869e-01, -5.6289e-01, 3.4401e-01, -8.1664e-02, 0.0),
    6: (-66.411, -1.7453e-02, -3.9051e-02, 1.7449e-02, -4.705e-02, 3.3188e-02, -2.7359e-03, 0.0),
    7: (46.427, -9.1934e-02, 8.8077e-02, -1.1089e-01, -1.11e-01, 3.0609e-01, -2.0898e-01, 4.5618e-02),
    8: (-0.11607, -4.0428e-02, 2.3682e-01, -4.2494e-01, 4.0657e-01, -1.6986e-01, 1.93e-02, 0.0),
    9: (-4.0097, -1.7733e-01, 2.745e-01, -2.9924e-01, 2.1719e-01, -8.1239e-02, 1.1645e-02, 0.0),
    10: (-9.2468, -4.1967e-02, 4.3614e-02, -9.0825e-02, 5.2345e-02, -1.6567e-02, 2.3787e-03, 0.0),
    11: (-10.204, -1.334e-02, 6.9513e-03, -2.6266e-02, 1.1498e-02, -1.696e-03, 6.9594e-05, 0.0),
    12: (-1.0396, -3.7196e-01, 1.9124e-01, -5.888e-02, 1.3483e-02, -2.2583e-03, 2.3268e-04, -1.0543e-05),
    13: (-1.201, -2.9335e-01, 1.6884e-01, -7.5273e-02, 2.2643e-02, -4.1698e-03, 4.1779e-04, -1.7262e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435983B2/embodiment-3")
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
