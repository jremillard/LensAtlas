"""US10048466B2/embodiment-4: wide-angle lens, 6 elements, 2.45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.45 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.873, 3.957, (1.729, 54.5)),  # 1
    (2.45, 2.672, None),
    (36.364, 2.373, (1.634, 23.8)),
    (6.987, 0.552, None),
    (8.374, 3.957, (1.847, 23.8)),  # 5
    (8.049, 0.077, None),
    (INF, 0.1, None),  # 7: stop
    (5.996, 2.728, (1.754, 52.3)),
    (-7.02, 0.1, None),
    (3.833, 1.988, (1.62, 60.3)),  # 10
    (-6.6, 0.118, None),
    (80.535, 0.425, (1.66, 20.4)),
    (3.518, 1.143, None),
    (INF, 0.85, (1.517, 64.2)),
    (INF, 1.348, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-3.4227, -3.2557e-04, 2.7542e-06, 0.0),
    2: (-0.85267, 1.1251e-03, 2.6011e-04, 0.0),
    3: (10.0, 1.5052e-03, -1.9044e-04, -9.4086e-06),
    4: (2.4894, 2.8515e-03, -3.594e-04, 1.5459e-05),
    10: (-0.77603, -5.8409e-04, -2.9489e-04, 0.0),
    11: (-0.18274, -2.4204e-03, 6.2427e-04, 0.0),
    12: (-20.0, -8.6194e-03, 1.9032e-03, -4.3541e-05),
    13: (-0.83346, 2.689e-03, 1.9287e-03, -1.2633e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-4")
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
