"""US10996444B2/embodiment-7: miniature camera lens, 8 elements, 1.13 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.13 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.705, 1.1, (1.804, 46.6)),  # 1
    (3.381, 1.888, None),
    (1.973, 1.141, (1.522, 59.3)),
    (0.791, 1.226, None),
    (-4.589, 0.673, (1.544, 55.9)),  # 5
    (4.947, 0.05, None),
    (2.042, 0.81, (1.614, 26)),
    (-2.259, 0.068, None),
    (INF, 0.069, None),  # 9: stop
    (3.753, 0.609, (1.639, 23.5)),  # 10
    (0.591, 0.03, (1.485, 53.2)),
    (0.602, 1.21, (1.544, 55.9)),
    (-13.267, 0.327, None),
    (1.713, 1.409, (1.515, 60.6)),
    (8.341, 0.44, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.085, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.4062, -7.7729e-05, 3.3875e-04, 8.704e-06, 4.5481e-06, -2.2573e-19, 0.0),
    2: (-0.12439, -5.3068e-03, -1.1346e-03, 6.1726e-05, 5.5878e-03, 5.6604e-19, 0.0),
    3: (-1.8056, -7.036e-03, -2.7334e-02, -1.1619e-03, 1.9631e-03, 0.0, 0.0),
    4: (-0.90956, 6.1987e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (9.8522, -4.0955e-02, 2.9406e-02, -8.5384e-03, 0.0, 0.0, 0.0),
    6: (0.58536, 5.3427e-02, -1.5368e-01, 7.9239e-02, -1.2489e-02, -1.2735e-19, 0.0),
    7: (-0.17982, 1.0427e-01, -1.5526e-01, 5.3804e-02, -4.9094e-03, 4.0634e-20, 0.0),
    8: (-23.896, -8.0204e-03, -1.9497e-03, -6.5456e-02, 7.5002e-02, -7.4375e-21, 0.0),
    10: (-19.521, 1.794e-01, -4.4694e-01, 4.7643e-01, -1.6612e-01, 1.6429e-20, 0.0),
    11: (-0.78372, -2.0978e-01, -4.9159e-01, 7.8873e-01, -6.4651e-01, 1.8312e-01, 0.0),
    12: (-1.8733, 5.7822e-01, -1.5126e+00, 2.1178e+00, -1.5372e+00, 4.396e-01, 5.9583e-24),
    13: (84.781, -1.2996e-01, 1.0138e-01, -4.6299e-02, 1.0424e-02, 1.49e-19, 0.0),
    14: (-8.9094, 6.6214e-02, -1.3774e-01, 1.2359e-01, -6.5695e-02, 1.8825e-02, -2.3336e-03),
    15: (15.056, 1.6081e-01, -1.8116e-01, 9.4146e-02, -2.857e-02, 4.6007e-03, -3.0925e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12, 8: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10996444B2/embodiment-7")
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
