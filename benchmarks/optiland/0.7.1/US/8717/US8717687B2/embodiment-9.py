"""US8717687B2/embodiment-9: miniature camera lens, 5 elements, 2.75 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.75 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.33793, 0.648, (1.544, 55.9)),  # 1
    (-8.4781, 0.04, None),
    (INF, 0.008, None),  # 3: stop
    (-89.2857, 0.22, (1.65, 21.4)),
    (3.0068, 0.352, None),  # 5
    (-14.7572, 0.262, (1.65, 21.4)),
    (-23.5849, 0.08, None),
    (-1.94367, 0.723, (1.544, 55.9)),
    (-0.90043, 0.05, None),
    (4.4395, 0.78, (1.535, 56.3)),  # 10
    (1.01701, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.163, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.66707, 4.32613e-01, -6.31533e-01, 8.2133e-01, -5.21774e-01, -1.28512e-01, 1.81984e-01, 0.0),
    2: (11.5815, 1.30961e-01, -9.34124e-02, -7.89523e-01, 2.22488e+00, -2.41966e+00, 1.0127e+00, 0.0),
    4: (-1.0, 1.69085e-01, -2.06156e-01, 3.12027e-01, -1.57849e+00, 5.18913e+00, -4.51671e+00, 0.0),
    5: (-36.5037, 2.06113e-01, -4.27217e-01, 1.13699e+00, -2.35019e+00, 2.95508e+00, -1.14527e+00, 0.0),
    6: (-1.0, -5.05007e-01, 5.37283e-01, -4.77152e+00, 1.01887e+01, -1.10728e+01, 1.60455e-07, 4.0088e+00),
    7: (-1.0, -2.69257e-01, 8.39095e-01, -3.47625e+00, 7.56118e+00, -9.89441e+00, 7.03783e+00, -2.02948e+00),
    8: (-20.4866, -2.10799e-01, 8.63108e-01, -1.4478e+00, 1.1602e+00, -3.88497e-01, 3.04449e-02, 0.0),
    9: (-2.40466, -3.39697e-01, 4.07258e-01, -5.38344e-01, 4.54351e-01, -1.67212e-01, 3.27626e-02, 0.0),
    10: (-90.0, -2.82656e-01, 1.77008e-01, -2.45778e-02, -3.95399e-02, 2.43008e-02, -4.03954e-03, 0.0),
    11: (-4.20854, -1.71092e-01, 1.39035e-01, -8.14918e-02, 2.85695e-02, -5.59847e-03, 4.58135e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-9")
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
