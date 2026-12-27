"""US9030761B2/embodiment-5: miniature camera lens, 3 elements, 3.42 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.42 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.091, None),  # 1: stop
    (1.797, 0.495, (1.639, 23.5)),
    (121.155, 0.274, None),
    (-1.511, 0.74, (1.543, 56.5)),
    (-2.072, 0.48, None),  # 5
    (1.165, 0.35, (1.543, 56.5)),
    (1.025, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0051, 2.2596e-02, 1.8621e-01, -3.2833e-02, -1.9254e-01, -7.8767e-06, -2.3377e-06, -1.4925e-06),
    3: (90.0, 5.8859e-02, 9.9507e-02, 4.7745e-01, -1.7538e-01, -3.6786e-06, -2.3466e-06, -1.4948e-06),
    4: (-4.1473, 9.383e-02, 3.44e-01, 1.4288e-01, -2.6382e-01, -4.387e-03, -2.3206e-06, -1.4681e-06),
    5: (-4.6998, 6.2418e-03, 1.6494e-01, 7.5685e-02, -7.5728e-02, -3.8191e-02, -9.3379e-03, 4.767e-02),
    6: (-7.3134, -7.1067e-02, 1.976e-03, 1.0315e-03, 1.3099e-03, -5.2365e-04, -5.8428e-04, 1.8564e-04),
    7: (-5.2678, -8.0669e-02, 1.8658e-02, -3.9675e-03, -8.1684e-04, 1.7712e-04, 1.3042e-04, -4.4419e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030761B2/embodiment-5")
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
