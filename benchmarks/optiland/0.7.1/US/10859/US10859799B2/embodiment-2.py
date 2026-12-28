"""US10859799B2/embodiment-2: three-element f/1.4 camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 11.066 / 1.4
HALF_FIELD = 15.0001

L1 = L2 = (1.544, 55.96)
L3 = (1.643, 22.47)

ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, -0.5, None),
    (6.553797535, 1.5, L1, 0.3377906, -3.122931e-04, 3.040832e-05, -3.749404e-06, 6.046488e-08, 1.097245e-08, -7.561513e-10, 0),
    (25.41388915, 4.509, None, 0, 4.645587e-04, 4.845451e-05, -8.736744e-06, 8.594147e-07, -4.476805e-08, 5.973027e-10, 0),
    (-9.470359761, 1.5, L2, 0, 6.369324e-03, -5.530791e-04, 6.427801e-05, -5.5025e-06, 2.810843e-07, -5.64989e-09, 0),
    (-4.478014782, 0.823, None, 0, 1.015045e-02, -1.165809e-03, 1.62432e-04, -1.430891e-05, 7.200603e-07, -1.416464e-08, 0),
    (3.599152587, 1.007, L3, 0, -8.045464e-03, -7.234379e-04, -3.489032e-05, 2.328485e-05, -3.867973e-06, 3.064034e-07, -9.884893e-09),
    (2.497371944, 3.361, None, -0.6890513, -1.719708e-02, 8.231878e-04, -2.7191e-04, 5.747536e-05, -6.54336e-06, 3.967364e-07, -1.010512e-08),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 0.79, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd, angle=0.0):
    lens = Optic("US10859799B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],
            }  # starts with r^2
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            is_stop=i == 1,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, EPD, HALF_FIELD).paraxial.f2())}
for number in (1, 2, 3):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1).paraxial.f2())
print(json.dumps(out))
