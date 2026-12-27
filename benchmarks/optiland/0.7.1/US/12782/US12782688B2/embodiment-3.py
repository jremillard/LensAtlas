"""US12782688B2/embodiment-3: wide-angle lens, 10 elements, 6.26 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6.26 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.0, (1.517, 64.2)),  # 1
    (4.4346, 2.107, None),
    (INF, 0.375, None),
    (-26.0568, 2.427, (1.656, 21.3)),
    (-11.3869, 0.36, None),  # 5
    (INF, 2.824, None),  # 6: stop
    (-29.6606, 0.95, (1.808, 22.7)),
    (79.0023, 0.005, (1.55, 43.9)),
    (79.0023, 2.307, (1.755, 52.3)),
    (-12.1474, -0.974, None),  # 10
    (INF, 1.075, None),
    (26.5027, 2.857, (1.729, 54.7)),
    (-18.2676, 0.1, None),
    (23.2303, 4.472, (1.544, 55.9)),
    (-6.6388, 0.03, (1.485, 53.2)),  # 15
    (-6.6658, 0.936, (1.656, 21.3)),
    (27.7138, 1.613, None),
    (12.1405, 3.65, (1.656, 21.3)),
    (20.2627, 1.0, None),
    (INF, 0.9, (1.517, 64.2)),  # 20
    (INF, 2.136, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (47.6443, -5.309e-04, 1.688e-05, -1.508e-05, 4.634e-06, -7.117e-07, 5.389e-08, -1.592e-09),
    5: (8.1352, -1.874e-04, 2.571e-04, -8.455e-05, 1.674e-05, -1.829e-06, 1.055e-07, -2.441e-09),
    14: (12.6773, -3.104e-04, 1.142e-05, -9.18e-07, 2.762e-08, -3.848e-10, 0.0, 0.0),
    15: (0.0745165, 2.183e-03, -2.605e-04, 2.012e-05, -7.665e-07, 1.395e-08, -9.074e-11, 0.0),
    16: (0.0745165, 2.157e-03, -2.553e-04, 1.956e-05, -7.39e-07, 1.334e-08, -8.607e-11, 0.0),
    17: (-26.1448, -1.335e-03, 1.768e-05, -3.229e-07, 3.323e-08, -1.526e-09, 2.094e-11, 0.0),
    18: (-4.51149, -2.29e-03, 2.334e-05, -2.499e-06, 1.269e-07, -1.053e-09, -3.538e-11, 1.971e-13),
    19: (-25.3449, -8.969e-04, -5.741e-06, 5.763e-07, 1.13e-08, -1.661e-09, 7.285e-11, -1.195e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 5: 9, 6: 12, 7: 14, 9: 16, 10: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-3")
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
