"""US8514500B2/embodiment-8: miniature camera lens, 5 elements, 4.26 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.26 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.49369, 0.56, (1.592, 60.6)),  # 1
    (37.5513, -0.012, None),
    (INF, 0.086, None),  # 3: stop
    (-58.8184, 0.25, (1.607, 26.6)),
    (4.9718, 0.706, None),  # 5
    (-0.74187, 0.25, (1.607, 26.6)),
    (-0.93147, 0.05, None),
    (1.41689, 0.316, (1.544, 55.9)),
    (1.20181, 0.21, None),
    (9.9462, 1.374, (1.544, 55.9)),  # 10
    (-19.2033, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.427, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.10249, 8.64953e-03, -4.5647e-02, -2.20451e-02, -1.48256e-01, 1.09294e-01, -1.52973e-01, 1.1381e-01),
    2: (-22.464, -1.96124e-01, 3.07096e-02, 7.7199e-02, -6.50753e-02, -3.31857e-02, -1.28632e-01, 1.85593e-01),
    4: (-30.0, -5.93298e-02, 2.25694e-01, 8.1029e-02, -4.46236e-02, -8.71238e-03, 7.83397e-02, -2.18273e-02),
    5: (-27.7746, 1.4407e-01, 1.34095e-01, 1.25619e-01, -3.29946e-01, 3.37086e-01, 2.66104e-01, -9.75215e-02),
    6: (-3.8895, -4.54819e-01, 4.33678e-01, 3.74901e-02, -1.42277e-01, -2.02543e-01, 5.33194e-01, -5.05168e-01),
    7: (-1.87495, -3.80369e-02, 1.99072e-02, 1.34153e-01, 6.72133e-02, -6.89385e-02, -6.72356e-02, 4.11256e-02),
    8: (-12.878, -1.21169e-01, 2.18559e-02, -7.09891e-03, 1.66974e-03, 2.51729e-04, -4.02165e-05, 0.0),
    9: (-6.56852, -8.30683e-02, 2.41619e-02, -7.49646e-03, 1.19788e-03, 6.21551e-05, -6.33717e-05, 0.0),
    10: (-1.0, -1.4764e-02, 5.16576e-03, -5.12809e-04, -6.61207e-05, 6.83026e-07, 0.0, 0.0),
    11: (-1.0, -1.98343e-02, -1.46449e-03, 8.80855e-04, -1.88074e-05, -9.90989e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-8")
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
