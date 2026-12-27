"""US9256054B2/embodiment-6: miniature camera lens, 6 elements, 2.68 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.68 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.598, 0.414, (1.535, 56.3)),  # 1
    (2.519, 0.134, None),
    (INF, -0.079, None),  # 3: stop
    (1.449, 0.255, (1.514, 56.8)),
    (3.021, 0.218, None),  # 5
    (-23.975, 0.242, (1.65, 21.4)),
    (-23.557, 0.092, None),
    (-1.739, 0.484, (1.53, 55.8)),
    (-1.072, 0.077, None),
    (-3.827, 0.28, (1.614, 25.6)),  # 10
    (-5.61, 0.175, None),
    (1.376, 0.45, (1.64, 23.3)),
    (0.819, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.384, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.34697, -6.2476e-02, 6.5784e-02, -3.8749e-01, 7.2325e-01, -8.5607e-01, 5.0198e-01, 0.0),
    2: (-3.3909, -3.3634e-01, 2.4942e-01, 3.2578e-01, -2.1086e-01, -1.7647e+00, 3.3146e+00, 0.0),
    4: (-7.739, -4.0924e-02, -1.8887e-01, 4.2851e-01, 2.3433e+00, -8.9537e+00, 1.1443e+01, 0.0),
    5: (12.478, -1.7755e-01, -5.1679e-01, -6.5015e-01, 3.5393e+00, -9.4711e+00, 1.1007e+01, 0.0),
    6: (20.0, -2.8524e-01, -4.7835e-01, -1.6576e+00, -5.1907e-01, 4.3439e+00, 1.2657e+00, 0.0),
    7: (20.0, -1.0923e-01, 5.8081e-01, -3.4062e+00, 8.7443e+00, -1.1837e+01, 5.9517e+00, 0.0),
    8: (2.512, 5.0852e-02, 5.3635e-01, 1.4124e+00, -3.2404e+00, -1.5876e+00, 7.2242e+00, -4.0324e+00),
    9: (-0.24967, -1.7781e-03, -6.7907e-01, 2.7922e+00, -5.1908e+00, 4.9727e+00, -1.4871e+00, 0.0),
    10: (-6.6147, 2.7557e-01, -1.9893e+00, 8.0609e+00, -2.3312e+01, 3.8387e+01, -3.3221e+01, 1.1553e+01),
    11: (-2.4683, -3.8514e-01, 1.9871e+00, -5.835e+00, 9.0812e+00, -8.0229e+00, 3.7684e+00, -7.2615e-01),
    12: (-28.576, -5.0735e-01, 2.9932e-01, -5.0191e-02, -1.0767e-02, 2.3767e-03, 2.2014e-03, -8.9409e-04),
    13: (-6.6732, -2.4873e-01, 1.6037e-01, -7.0133e-02, 1.7525e-02, -2.2951e-03, 1.1865e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-6")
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
