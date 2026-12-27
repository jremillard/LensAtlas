"""US8441746B2/embodiment-6: miniature camera lens, 6 elements, 1.4 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.4 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.98, 1.17, (1.804, 46.6)),  # 1
    (2.638, 2.03, None),
    (-4.6246, 3.197, (1.634, 23.8)),
    (-3.2572, 0.115, None),
    (INF, 0.239, None),  # 5: stop
    (-1.65766, 1.161, (1.535, 56.3)),
    (-1.77751, 0.1, None),
    (2.84453, 1.443, (1.535, 56.3)),
    (-1.64071, 0.119, None),
    (-1.23786, 0.549, (1.634, 23.8)),  # 10
    (4.1496, 0.1, None),
    (2.55998, 1.677, (1.535, 56.3)),
    (-2.38303, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.5, None),  # 15
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-12.7715, -9.37027e-03, 1.97777e-03, -1.06818e-04, -7.57781e-06, -1.98011e-23),
    4: (-25.0525, -4.00877e-02, 6.1648e-02, -6.50013e-02, 2.15978e-02, -1.98011e-23),
    6: (0.945638, 1.0042e-01, -1.75604e-01, 1.88498e-01, -1.58537e-01, -1.98011e-23),
    7: (0.442429, -3.70307e-02, -2.5687e-02, 3.45556e-02, -1.19935e-02, -1.98011e-23),
    8: (-0.497611, -5.30149e-02, -1.58356e-02, 1.09255e-02, -1.83987e-03, -1.98011e-23),
    9: (-5.61387, -6.65608e-02, 2.28613e-03, 5.44174e-03, -9.82856e-04, -1.98011e-23),
    10: (-1.91178, 2.49823e-02, -3.02006e-03, -4.81285e-04, 2.24602e-04, -1.98011e-23),
    11: (2.50458, 2.16554e-03, -1.97246e-03, -1.15787e-04, -1.87045e-04, 0.0),
    12: (-0.909652, -1.53511e-02, -9.2412e-03, 4.3619e-03, -5.54381e-04, 0.0),
    13: (-6.07021, -1.02703e-02, 3.85971e-03, -2.39172e-03, 4.46109e-04, -1.98011e-23),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441746B2/embodiment-6")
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
