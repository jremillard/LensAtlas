"""US10073247B2/table-3: wide-angle lens, 5 elements, 1.95 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.95 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.0, (1.63, 33.8)),  # 1
    (2.806, 3.817, None),
    (4.914, 0.8, (1.634, 20.4)),
    (2.926, 0.53, None),
    (16.916, 1.811, (1.566, 30.2)),  # 5
    (-2.611, -0.405, None),
    (INF, 0.505, None),  # 7: stop
    (7.578, 3.629, (1.816, 23.8)),
    (-3.973, 0.1, None),
    (-3.438, 0.952, (1.63, 60.1)),  # 10
    (INF, 1.0, None),
    (INF, 0.4, (1.508, 64.2)),
    (INF, 0.858, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.41024, -9.9537e-03, -3.5876e-03, 7.15e-04, -2.6165e-04, 0.0),
    4: (1.159, -3.997e-03, -2.7422e-03, 7.4815e-04, 4.5602e-05, 6.422e-18),
    5: (-82.61, 1.0279e-03, 2.2269e-04, -2.6687e-04, 2.1483e-04, 0.0),
    6: (0.18811, 7.2772e-04, -5.9604e-04, 1.9363e-04, -5.5602e-05, 6.411e-18),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073247B2/table-3")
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
