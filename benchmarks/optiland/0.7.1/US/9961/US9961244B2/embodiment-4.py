"""US9961244B2/embodiment-4: camera lens, 7 elements, 5.71 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.71 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.71, 1.0, (1.569, 56)),  # 1
    (4.832, 3.75, None),
    (10.33, 1.91, (1.729, 54.7)),
    (INF, 0.1, None),
    (INF, 0.01, None),  # 5: stop
    (7.209, 2.47, (1.743, 49.3)),
    (-19.567, 1.54, None),
    (-7.765, 0.8, (1.847, 23.8)),
    (5.183, 3.61, (1.804, 46.6)),
    (-6.861, 0.1, None),  # 10
    (7.935, 0.77, (1.639, 23.5)),
    (4.82, 0.281, None),
    (2.485, 0.8, (1.639, 23.5)),
    (2.555, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),  # 15
    (INF, 0.872, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (6.0103, 1.0855e-03, -2.3734e-03, 3.6873e-04, -6.793e-05, 5.9222e-06, -2.3883e-07),
    12: (1.1713, -1.4813e-02, 1.828e-03, -5.3879e-04, 5.4902e-05, -2.234e-06, 6.2203e-20),
    13: (-4.3483, -6.1667e-03, -2.2264e-03, 3.834e-04, -1.8615e-05, 4.009e-15, 4.624e-17),
    14: (-0.51977, -2.7827e-02, 4.8473e-04, 1.1935e-04, -9.8418e-06, -2.3161e-17, -2.8404e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9961244B2/embodiment-4")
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
