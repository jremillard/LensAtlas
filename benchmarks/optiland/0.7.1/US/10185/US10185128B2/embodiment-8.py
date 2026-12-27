"""US10185128B2/embodiment-8: miniature camera lens, 5 elements, 3.31 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.31 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.674, 0.61, (1.545, 56)),
    (-18.857, 0.035, None),
    (37.403, 0.21, (1.634, 23.8)),
    (4.709, 0.39, None),  # 5
    (INF, 0.21, (1.671, 19.3)),
    (6.131, 0.191, None),
    (-3.754, 0.954, (1.544, 55.9)),
    (-0.764, 0.052, None),
    (5.087, 0.499, (1.515, 56.5)),  # 10
    (0.739, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.739, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.1493, 1.2507e-01, -4.634e-02, -3.294e-01, 7.2723e-01, -8.8029e-01, 3.8928e-01, 0.0),
    3: (9.6813, -2.7323e-01, 7.3411e-01, -1.3939e+00, 1.2689e+00, -4.5865e-01, 2.1931e-02, 0.0),
    4: (90.0, -2.3016e-01, 1.1029e+00, -2.0484e+00, 2.2587e+00, -1.1521e+00, 2.8872e-01, 0.0),
    5: (-11.912, -4.9295e-02, 3.3666e-01, -3.7749e-01, -1.3838e-01, 5.6934e-01, -2.9431e-01, 0.0),
    6: (0.0, -5.0335e-01, 9.6785e-02, -2.3602e-01, 2.8013e-01, -7.8069e-01, 5.2171e-01, 0.0),
    7: (-22.054, -3.5474e-01, 2.7322e-02, 5.0307e-02, 2.1805e-01, -3.4668e-01, 1.9379e-01, -1.2742e-02),
    8: (-31.417, -3.9556e-02, -1.8499e-02, -6.4326e-01, 1.7885e+00, -1.8697e+00, 9.0427e-01, -1.7155e-01),
    9: (-3.4377, -1.2936e-01, -1.0129e-01, 3.1903e-01, -4.3718e-01, 3.3443e-01, -1.2108e-01, 1.6188e-02),
    10: (-1.0, -1.8374e-01, -2.2147e-02, 1.0309e-01, -6.7368e-02, 2.1654e-02, -3.5101e-03, 2.2728e-04),
    11: (-4.9567, -1.1981e-01, 5.77e-02, -2.1178e-02, 5.0884e-03, -7.7804e-04, 6.6329e-05, -2.3584e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185128B2/embodiment-8")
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
