"""US9001434B2/embodiment-8: miniature camera lens, 6 elements, 9.41 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.41 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.646, 1.529, (1.587, 59.5)),  # 1
    (24.048, 0.059, None),
    (INF, 0.857, None),  # 3: stop
    (10.778, 0.4, (1.64, 23.3)),
    (6.006, 0.343, None),  # 5
    (18.735, 1.866, (1.535, 55.7)),
    (-5.903, 0.656, None),
    (-1.693, 0.79, (1.64, 23.3)),
    (-2.652, 0.156, None),
    (4.603, 1.578, (1.535, 55.7)),  # 10
    (INF, 0.892, None),
    (-13.87, 2.374, (1.544, 55.9)),
    (8.12, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.9, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.32504, 6.8875e-06, -1.6378e-05, -4.8234e-06, -1.4269e-06, 0.0, 0.0, 0.0),
    2: (-41.514, -1.2393e-03, 9.7646e-05, -2.3094e-04, 8.1444e-05, -1.1517e-05, 0.0, 0.0),
    4: (-42.05, -6.6525e-03, 4.4418e-04, -1.7586e-04, 3.113e-05, -4.0952e-06, 1.3872e-07, 0.0),
    5: (1.8936, -1.1454e-02, 1.3832e-03, -2.5432e-04, 3.6251e-05, -3.1142e-06, 1.1253e-07, 0.0),
    6: (4.9145, -3.1021e-03, 1.416e-04, -2.0643e-05, -2.8915e-06, 6.4568e-07, -2.038e-08, 0.0),
    7: (1.0595, -1.7683e-03, 4.7616e-05, -8.0984e-05, 1.9314e-05, -1.929e-06, 7.0945e-08, 0.0),
    8: (-2.743, -5.5142e-03, 1.7432e-04, 1.3124e-05, 3.6809e-06, -2.4174e-08, -1.2473e-08, 0.0),
    9: (-3.244, -3.2984e-03, -3.9394e-05, 1.2973e-05, 3.3667e-07, 1.3619e-08, 3.6148e-10, 0.0),
    10: (-10.568, -3.4041e-03, 8.582e-04, -1.5643e-04, 1.6028e-05, -1.1521e-06, 4.6596e-08, -7.4977e-10),
    11: (0.0, -1.9452e-03, 3.8637e-04, -1.873e-05, -2.0185e-06, 2.0925e-07, -6.5682e-09, 7.0195e-11),
    12: (2.7389, -3.3709e-03, -1.2791e-04, 3.8014e-05, -2.1446e-06, 5.7844e-08, -7.782e-10, 3.9913e-12),
    13: (-0.18093, -2.9508e-03, 1.595e-05, 2.4193e-06, -1.0574e-07, 1.9207e-09, -1.7491e-11, 6.0921e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001434B2/embodiment-8")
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
