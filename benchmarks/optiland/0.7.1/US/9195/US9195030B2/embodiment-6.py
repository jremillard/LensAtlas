"""US9195030B2/embodiment-6: miniature camera lens, 6 elements, 3.35 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.35 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.26, None),  # 1: stop
    (1.522, 0.351, (1.544, 55.9)),
    (1.841, 0.158, None),
    (1.861, 0.38, (1.544, 55.9)),
    (3.674, 0.082, None),  # 5
    (16.606, 0.368, (1.544, 55.9)),
    (-2.256, 0.153, None),
    (-1.101, 0.559, (1.64, 23.3)),
    (-2.866, 0.093, None),
    (1.946, 0.647, (1.544, 55.9)),  # 10
    (8.214, 0.583, None),
    (3.936, 0.406, (1.535, 55.7)),
    (1.308, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0636, -5.3137e-02, -1.1947e-01, 7.4113e-01, -2.0443e+00, 2.4993e+00, -1.2164e+00, 0.0),
    3: (1.3764, -1.6373e-01, 7.6924e-02, 6.4667e-02, -7.0993e-01, 1.076e+00, -8.1307e-01, 0.0),
    4: (-8.481, -4.4736e-02, -9.6572e-02, -3.9059e-01, 1.1305e+00, -2.1312e+00, 1.1122e+00, 0.0),
    5: (-18.723, -1.1712e-01, -6.1151e-01, 8.5487e-01, -1.8442e+00, 2.7184e+00, -1.3353e+00, 0.0),
    6: (-27.062, -1.4025e-01, -2.3938e-01, -6.6743e-01, 1.5183e+00, -3.0014e-01, -4.2626e-01, 0.0),
    7: (-1.7521, -8.8506e-02, -2.0951e-01, -5.0684e-02, 1.0855e+00, -1.5281e+00, 7.1657e-01, 0.0),
    8: (-0.58361, 1.213e-01, -3.657e-01, 9.6449e-01, -1.2184e+00, 8.9773e-01, -2.5801e-01, 0.0),
    9: (1.9753, -1.5757e-01, 3.6917e-01, -3.971e-01, 3.4027e-01, -1.5538e-01, 2.727e-02, 0.0),
    10: (-18.087, -5.8618e-03, -5.3021e-02, 4.6976e-02, -2.1002e-02, 2.3981e-03, 1.0468e-03, -3.6211e-04),
    11: (-2.8489, 4.326e-02, -8.9283e-02, 6.3417e-02, -2.5195e-02, 5.5337e-03, -6.1475e-04, 2.3855e-05),
    12: (-12.53, -3.2015e-01, 2.3995e-01, -1.3859e-01, 5.2729e-02, -1.1548e-02, 1.3241e-03, -6.2599e-05),
    13: (-5.9753, -1.5457e-01, 1.0814e-01, -5.3669e-02, 1.7059e-02, -3.4008e-03, 3.7754e-04, -1.7422e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195030B2/embodiment-6")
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
