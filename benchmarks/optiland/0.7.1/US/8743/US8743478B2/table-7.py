"""US8743478B2/table-7: miniature camera lens, 5 elements, 4.71 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.71 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.614961, 0.575, (1.544, 55.9)),  # 1
    (-75.802175, 0.082, None),
    (INF, 0.115, None),  # 3: stop
    (-41.465666, 0.3, (1.634, 23.8)),
    (2.622202, 0.189, None),  # 5
    (-12.279317, 0.755, (1.544, 55.9)),
    (-2.761231, 0.333, None),
    (11.494253, 0.353, (1.607, 26.6)),
    (-52.356021, 0.596, None),
    (-4.528541, 0.94, (1.535, 56.3)),  # 10
    (3.292141, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.377232, -5.2287e-03, 6.96863e-03, -2.65604e-02, 4.52653e-02, -3.33437e-02, 0.0, 0.0),
    2: (20.0, -1.75425e-02, 1.17248e-02, 4.20783e-02, -1.18182e-01, 7.28858e-02, 0.0, 0.0),
    4: (-20.0, -1.21265e-01, 1.55859e-01, -1.90005e-01, 3.92269e-01, -4.44021e-01, 0.0, 0.0),
    5: (2.8342, -1.29426e-01, 9.41042e-02, 7.51996e-03, -3.64954e-02, 3.07005e-01, 0.0, 0.0),
    6: (9.93468, -9.55645e-02, -1.99603e-01, 5.27565e-01, -1.18794e+00, 1.43618e+00, 0.0, 0.0),
    7: (-3.43499, -1.11705e-01, -4.64337e-02, 5.15033e-02, -9.8753e-03, 2.62131e-03, 0.0, 0.0),
    8: (-19.9975, -4.79359e-02, -4.82513e-02, 8.3336e-02, -1.77482e-02, -1.07602e-02, 2.96551e-03, 0.0),
    9: (-19.768, -3.18944e-02, -3.06928e-02, 7.70559e-02, -4.24349e-02, 1.21395e-02, -2.39441e-03, 0.0),
    10: (-18.3019, -2.08847e-01, 3.31188e-02, 1.41605e-02, -3.43286e-03, -4.42682e-03, -1.1033e-03, 8.47509e-04),
    11: (-15.3251, -8.6077e-02, 2.54167e-02, -6.30106e-03, 7.08448e-04, 2.17917e-05, -2.35145e-05, 2.64648e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743478B2/table-7")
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
