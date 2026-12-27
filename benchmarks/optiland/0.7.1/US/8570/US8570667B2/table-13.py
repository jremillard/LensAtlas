"""US8570667B2/table-13: miniature camera lens, 3 elements, 4.24 mm, f/3.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 3.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.057, None),  # 1: stop
    (-36.0359, 1.452, (1.544, 55.9)),
    (-1.6106, 0.887, None),
    (-0.50568, 0.376, (1.65, 21.4)),
    (-1.01741, 0.1, None),  # 5
    (2.25027, 1.161, (1.535, 56.3)),
    (-4.8579, 1.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.532, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -4.25627e-02, -4.48181e-02, 3.29407e-01, -1.05283e+00, 1.19598e+00, -3.73472e-01, 0.0),
    3: (-0.919965, -1.71384e-02, -1.98792e-02, -7.94133e-03, 2.91935e-02, 4.02167e-02, -7.72967e-02, 2.85566e-02),
    4: (-1.72311, -3.84307e-02, 2.75338e-02, 5.10348e-03, 1.2585e-02, -8.79619e-03, -7.00534e-04, 0.0),
    5: (-2.94595, -1.987e-02, 9.95096e-03, -4.08192e-03, 1.33015e-03, 5.69771e-04, -3.27449e-04, 0.0),
    6: (-14.2975, 1.1224e-02, -9.05844e-04, -3.10137e-04, -9.41985e-05, 2.28896e-05, -2.79117e-06, 0.0),
    7: (0.0, 4.55902e-02, -3.59648e-03, -9.05106e-05, -1.80965e-04, 4.11992e-05, -2.45088e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-13")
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
