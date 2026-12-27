"""US12210139B2/embodiment-8: wide-angle lens, 10 elements, 6.04 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.04 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.6571, 0.7, (1.693, 53.2)),  # 1
    (4.7898, 1.262, None),
    (14.5729, 3.2, (2.001, 25.4)),
    (97.3178, 0.194, None),
    (INF, 0.399, None),  # 5: stop
    (-7.2385, 1.2, (1.723, 38)),
    (15.0713, 0.005, (1.514, 38.8)),
    (15.0713, 2.556, (1.713, 53.9)),
    (-8.3557, 0.635, None),
    (INF, -0.535, None),  # 10
    (13.2339, 4.828, (1.693, 53.2)),
    (-8.3706, 0.1, None),
    (43.967, 3.802, (1.729, 54.7)),
    (-6.9378, 0.005, (1.514, 38.8)),
    (-6.9378, 1.611, (1.847, 23.8)),  # 15
    (69.2926, 0.399, None),
    (-144.9275, 4.782, (1.564, 60.8)),
    (INF, 1.5, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 0.53, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (31.5559, 1.93084e-03, -1.76036e-04, 9.74962e-06, -2.82761e-07, 3.22836e-09),
    2: (-1.06398, 3.729e-03, 4.68685e-06, -1.80447e-05, 2.68157e-06, -6.93391e-08),
    11: (3.19431, -2.51288e-04, 1.09754e-05, -5.45247e-07, 2.46513e-08, -3.77266e-10),
    12: (-0.315105, 3.55318e-04, 3.40957e-06, 4.57619e-07, -1.97328e-08, 6.21348e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-8")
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
