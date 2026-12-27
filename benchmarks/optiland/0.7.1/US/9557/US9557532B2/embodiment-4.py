"""US9557532B2/embodiment-4: miniature camera lens, 6 elements, 4.13 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.13 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.344, None),  # 1: stop
    (1.408, 0.419, (1.544, 55.9)),
    (3.214, 0.085, None),
    (2.37, 0.24, (1.634, 23.8)),
    (1.381, 0.148, None),  # 5
    (3.121, 0.623, (1.544, 55.9)),
    (-5.269, 0.193, None),
    (-47.178, 0.24, (1.544, 55.9)),
    (35.793, 0.534, None),
    (-1.095, 0.298, (1.634, 23.8)),  # 10
    (-1.324, 0.127, None),
    (3.748, 0.891, (1.53, 55.8)),
    (1.974, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.34, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.31467, -1.1051e-02, 4.459e-02, -7.3014e-02, 2.5003e-02, 9.3436e-02, -5.832e-02, 0.0),
    3: (-15.461, -3.9185e-02, 1.9751e-01, -6.9523e-02, -1.8819e-02, 4.0514e-02, -4.9178e-03, 0.0),
    4: (-30.331, -9.6879e-02, 1.3319e-01, 6.9338e-02, -1.9691e-01, 6.7194e-02, 5.6841e-03, 0.0),
    5: (-6.698, 2.4404e-02, 8.4389e-02, 1.0978e-01, -2.6933e-01, 1.1826e-01, 5.7428e-02, 0.0),
    6: (-21.687, 6.94e-02, 1.2295e-02, -1.8062e-02, 1.7628e-02, 2.0432e-03, 0.0, 0.0),
    7: (-88.719, -1.3587e-01, 1.485e-02, -2.3e-02, -2.4537e-02, 2.4427e-02, 0.0, 0.0),
    8: (-61.88, -1.5083e-01, -1.3804e-01, -5.8529e-02, 8.126e-03, 2.1865e-02, 6.8645e-02, -6.0717e-02),
    9: (-42.992, -3.2635e-02, -8.2715e-02, 1.5211e-02, 1.7621e-02, -4.8225e-03, 1.675e-03, 0.0),
    10: (-4.5156, -9.6215e-02, -7.3156e-03, 9.0877e-02, -6.052e-02, -3.4512e-03, 4.1214e-03, -5.6515e-04),
    11: (-0.55643, 4.8271e-02, -3.7091e-02, 3.2445e-02, 9.8039e-03, -5.1224e-03, -3.9495e-03, 1.476e-03),
    12: (-70.568, -1.796e-01, 9.6265e-02, -6.5224e-02, 3.8467e-02, -1.2281e-02, 1.8986e-03, -1.1246e-04),
    13: (-10.718, -6.0086e-02, 2.6385e-02, -1.3446e-02, 4.4744e-03, -9.1118e-04, 1.0148e-04, -4.7057e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557532B2/embodiment-4")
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
