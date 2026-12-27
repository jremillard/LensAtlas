"""US10928608B2/embodiment-7: wide-angle lens, 6 elements, 3.42 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.42 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.406, 0.486, (1.545, 56.1)),  # 1
    (5.252, 0.188, None),
    (INF, 0.125, None),  # 3: stop
    (-7.954, 0.501, (1.544, 56)),
    (-1.944, -0.22, None),  # 5
    (INF, 0.25, None),
    (INF, 0.25, (1.66, 20.4)),
    (4.048, 0.291, None),
    (INF, 0.467, (1.566, 37.4)),
    (6.34, 0.255, None),  # 10
    (-5.606, 1.286, (1.544, 56)),
    (-0.946, 0.03, None),
    (1.827, 0.554, (1.582, 30.2)),
    (0.739, 1.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.128, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.3974, 8.4755e-03, 7.9251e-03, -2.3389e-02, 2.1285e-02, -1.6349e-02, 4.4297e-03, 0.0, 0.0, 0.0),
    2: (8.5031, -1.8477e-02, -1.9122e-02, -9.1985e-03, -4.4871e-03, 1.1957e-02, -3.5216e-03, 0.0, 0.0, 0.0),
    4: (-19.702, -6.1773e-02, -2.1816e-02, -1.9625e-03, -8.0861e-02, 1.058e-01, -4.7311e-02, 0.0, 0.0, 0.0),
    5: (-0.73312, 6.5003e-02, -3.1721e-01, 4.6809e-01, -4.5137e-01, 1.9981e-01, -2.4025e-02, 0.0, 0.0, 0.0),
    7: (0.0, -3.1689e-02, -1.1875e-01, 1.6547e-01, -2.3785e-01, 2.1929e-01, -1.284e-01, 2.8946e-02, 0.0, 0.0),
    8: (-63.536, -1.8354e-02, 4.0785e-03, -5.2329e-02, 6.7892e-02, -4.6289e-02, 1.707e-02, -2.6175e-03, 0.0, 0.0),
    9: (0.0, -1.3972e-01, 6.6679e-02, -3.6398e-02, -1.0959e-02, 3.11e-02, -1.3715e-02, 1.8284e-03, 0.0, 0.0),
    10: (-0.074288, -1.1828e-01, 7.8461e-02, -6.5451e-02, 3.8959e-02, -1.628e-02, 3.1448e-03, -1.5254e-04, 0.0, 0.0),
    11: (7.3308, -9.8672e-03, -2.5232e-02, 9.6044e-02, -1.4715e-01, 1.3314e-01, -7.4098e-02, 2.423e-02, -4.2211e-03, 3.0124e-04),
    12: (-3.689, -1.2583e-01, 7.4934e-02, -5.531e-02, 3.9287e-02, -2.1825e-02, 8.0909e-03, -1.751e-03, 1.9731e-04, -8.9278e-06),
    13: (-0.89096, -1.2136e-01, 4.3698e-02, -1.3776e-02, 3.0329e-03, -4.3846e-04, 4.086e-05, -2.3633e-06, 7.7137e-08, -1.0856e-09),
    14: (-3.2954, -2.7688e-02, 6.3404e-03, -1.1163e-03, 1.258e-04, -8.8942e-06, 4.1167e-07, -1.4289e-08, 4.1235e-10, -6.834e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10928608B2/embodiment-7")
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
