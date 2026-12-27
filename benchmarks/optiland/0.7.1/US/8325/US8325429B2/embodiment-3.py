"""US8325429B2/embodiment-3: miniature camera lens, 5 elements, 3.71 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.71 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.72233, 0.522, (1.544, 55.9)),  # 1
    (17.439, 0.035, None),
    (INF, 0.005, None),  # 3: stop
    (3.5724, 0.28, (1.634, 23.8)),
    (2.06413, 0.466, None),  # 5
    (-22.1589, 0.28, (1.634, 23.8)),
    (39.5502, 0.107, None),
    (-2.67316, 1.004, (1.544, 55.9)),
    (-0.79236, 0.043, None),
    (3.9648, 0.474, (1.53, 55.8)),  # 10
    (0.83298, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.673, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.34714, 2.14267e-01, -2.38722e-01, 2.36266e-01, -2.30972e-01, 1.36699e-01, -6.3742e-02, 0.0),
    2: (-73.9758, -5.78453e-02, 9.51983e-02, -2.62008e-01, 2.35166e-01, -1.30171e-01, 2.59403e-02, 0.0),
    4: (-4.0035, -3.22421e-02, 8.55417e-02, 1.59755e-01, -9.29726e-01, 1.47907e+00, -7.91055e-01, 0.0),
    5: (-10.6945, 1.46641e-01, -1.4386e-01, 3.60806e-01, -4.28931e-01, 2.05872e-01, 3.75938e-02, 0.0),
    6: (83.4774, -1.45404e-01, -3.37313e-01, 4.70946e-01, -5.84901e-01, 3.49272e-01, 0.0, 0.0),
    7: (8.79978, -1.82212e-02, -1.20186e-01, 4.32936e-02, 2.73759e-02, -1.26625e-02, 0.0, 0.0),
    8: (2.75311, 1.30496e-01, 6.45182e-02, -2.34599e-01, 2.76377e-01, -1.43321e-01, 3.07757e-02, -1.05124e-03),
    9: (-3.82107, -2.05038e-01, 1.56779e-01, -1.23131e-01, 5.57971e-02, -2.74131e-03, -1.30597e-03, -3.78004e-04),
    10: (1.93095, -1.55578e-01, 3.74929e-02, 3.76657e-04, -2.25675e-03, 5.76331e-04, -5.25924e-05, 0.0),
    11: (-5.90033, -8.53522e-02, 3.26377e-02, -1.03212e-02, 2.26481e-03, -2.96395e-04, 1.77256e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8325429B2/embodiment-3")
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
