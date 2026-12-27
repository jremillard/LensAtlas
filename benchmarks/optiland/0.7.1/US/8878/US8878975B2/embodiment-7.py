"""US8878975B2/embodiment-7: miniature camera lens, 4 elements, 3.52 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.52 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.22027, 0.53, (1.544, 55.9)),  # 1
    (-26.3036, -0.001, None),
    (INF, 0.035, None),  # 3: stop
    (-4.875, 0.24, (1.64, 23.3)),
    (7.3669, 0.2, None),  # 5
    (INF, 0.463, None),
    (-2.21311, 0.907, (1.544, 55.9)),
    (-0.97707, 0.26, None),
    (-10.199446, 0.434, (1.544, 55.9)),
    (1.296378, 0.5, None),  # 10
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.431, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.504525, 1.70606e-02, -4.18171e-02, 1.14426e-01, -3.36457e-01, 0.0, 0.0, 0.0),
    2: (-50.0, -3.86387e-02, 1.97377e-02, -1.47013e-01, 2.16789e-02, 0.0, 0.0, 0.0),
    4: (-49.3579, 1.80951e-01, 3.54537e-03, -8.22598e-02, 2.12227e-01, 5.46538e-02, 0.0, 0.0),
    5: (91.2119, 3.27984e-01, -1.41572e-01, 2.62025e-01, 0.0, 0.0, 0.0, 0.0),
    7: (3.21606, -1.90543e-02, -3.70935e-02, -3.48385e-02, -2.12606e-01, 4.314e-01, -7.78707e-02, -4.34666e-01),
    8: (-3.96445, -1.51522e-01, 9.91963e-02, -4.58362e-02, -1.15653e-02, 1.30139e-02, 2.85332e-03, -3.55032e-03),
    9: (22.2093, -7.22113e-02, 3.04849e-02, -1.8333e-03, -5.23816e-04, -1.20641e-04, 4.45191e-05, -1.52191e-06),
    10: (-8.80037, -7.37793e-02, 2.9347e-02, -8.53251e-03, 1.31579e-03, -2.91718e-05, -1.88008e-05, 1.70109e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-7")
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
