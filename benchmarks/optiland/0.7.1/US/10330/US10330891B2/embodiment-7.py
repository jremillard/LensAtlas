"""US10330891B2/embodiment-7: miniature camera lens, 6 elements, 3.43 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.43 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.069, None),  # 1: stop
    (2.549, 0.4, (1.544, 55.9)),
    (16.883, 0.03, None),
    (15.699, 0.506, (1.544, 55.9)),
    (-3.294, 0.05, None),  # 5
    (3.759, 0.24, (1.66, 20.4)),
    (1.721, 0.388, None),
    (7.16, 0.313, (1.583, 30.2)),
    (7.984, 0.338, None),
    (-76.201, 0.636, (1.544, 55.9)),  # 10
    (-1.481, 0.123, None),
    (4.955, 0.62, (1.544, 55.9)),
    (0.935, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.338, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.6336, -4.4279e-02, -4.118e-02, -9.8324e-02, 1.2782e-01, -4.343e-03, -3.5159e-02, 0.0),
    3: (-50.0, -3.3447e-01, 4.6442e-01, -3.0521e-02, -3.082e-01, 5.672e-02, 9.2771e-02, 0.0),
    4: (-40.466, -2.3962e-01, 5.0294e-01, 1.782e-01, -8.5788e-01, 6.0241e-01, -1.2805e-01, 0.0),
    5: (-64.95, -2.3449e-01, 7.002e-01, -1.6415e+00, 2.2749e+00, -1.6318e+00, 4.5587e-01, 0.0),
    6: (-14.713, -1.5096e-01, 3.6813e-01, -1.0291e+00, 1.5219e+00, -1.0734e+00, 2.8641e-01, 0.0),
    7: (0.34805, -2.12e-01, 2.998e-01, -5.5722e-01, 6.6474e-01, -4.016e-01, 9.5013e-02, 0.0),
    8: (-0.40189, -8.5317e-02, -1.3189e-01, 4.3396e-01, -5.4457e-01, 3.2042e-01, -7.0672e-02, 0.0),
    9: (5.1358, -4.8393e-02, -2.5843e-01, 3.7979e-01, -2.4547e-01, 3.9778e-02, 2.6315e-02, -7.6246e-03),
    10: (-1.0001, 1.9451e-01, -2.6108e-01, 1.1326e-01, 9.6863e-03, -3.4904e-02, 1.3453e-02, -1.5651e-03),
    11: (-2.2364, 2.2585e-01, -2.1238e-01, 4.7545e-02, 2.3321e-02, -1.3014e-02, 2.1489e-03, -1.1816e-04),
    12: (-90.0, -1.8724e-01, 3.6746e-02, -9.5437e-02, 1.0472e-01, -4.285e-02, 7.8329e-03, -5.4547e-04),
    13: (-4.92, -1.0117e-01, 4.331e-02, -1.4819e-02, 3.645e-03, -5.856e-04, 5.2083e-05, -1.9212e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-7")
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
