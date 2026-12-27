"""US10901183B2/embodiment-8: miniature camera lens, 7 elements, 4.48 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.48 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.398, None),  # 1: stop
    (1.795, 0.521, (1.545, 56.1)),
    (4.69, 0.062, None),
    (2.978, 0.285, (1.682, 19)),
    (2.272, 0.401, None),  # 5
    (12.698, 0.573, (1.544, 56)),
    (-16.974, 0.218, None),
    (15.174, 0.398, (1.614, 26)),
    (14.721, 0.34, None),
    (-3.099, 0.357, (1.566, 37.4)),  # 10
    (-3.12, 0.052, None),
    (1.918, 0.569, (1.544, 56)),
    (1.727, 0.932, None),
    (-196.078, 0.287, (1.566, 37.4)),
    (5.775, 0.202, None),  # 15
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.055, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.037738, -8.4088e-03, 4.9409e-02, -1.4611e-01, 2.4947e-01, -2.4023e-01, 1.2153e-01, -2.5095e-02),
    3: (-16.812, -1.0238e-01, 1.5757e-01, -1.0232e-01, 3.2351e-02, -2.9478e-02, 4.0219e-02, -1.6342e-02),
    4: (-18.93, -6.5158e-02, 9.0377e-02, 5.4268e-02, -2.2893e-01, 2.4704e-01, -1.1585e-01, 1.8968e-02),
    5: (-3.6818, 4.4087e-03, -5.3667e-02, 3.8537e-01, -7.5009e-01, 7.7087e-01, -3.9858e-01, 8.2037e-02),
    6: (-65.669, -2.4621e-02, 4.5579e-02, -1.7395e-01, 3.1376e-01, -3.2059e-01, 1.6704e-01, -3.4208e-02),
    7: (-90.0, -6.3449e-02, 7.4695e-02, -2.1507e-01, 2.7232e-01, -1.9836e-01, 7.4662e-02, -1.1405e-02),
    8: (2.6044, -9.6345e-02, 1.4774e-01, -3.1875e-01, 3.5542e-01, -2.29e-01, 7.9614e-02, -1.1906e-02),
    9: (-19.903, -4.9032e-02, 3.8449e-02, -6.4996e-02, 4.5282e-02, -1.4929e-02, 2.4179e-03, -1.8291e-04),
    10: (-62.567, 3.0601e-02, -7.2214e-02, 6.4943e-02, -3.9167e-02, 8.7984e-03, 6.9044e-04, -3.755e-04),
    11: (1.0937, 8.5046e-02, -1.1306e-01, 1.1424e-01, -6.6027e-02, 2.0769e-02, -3.2909e-03, 2.0717e-04),
    12: (-13.226, -7.9539e-02, 1.7672e-02, -7.6331e-03, 2.3328e-03, -2.3816e-04, -4.7231e-06, 1.3861e-06),
    13: (-9.2143, -1.7805e-02, -2.6043e-03, 2.6436e-03, -1.0232e-03, 1.9823e-04, -1.8939e-05, 7.0118e-07),
    14: (-90.0, -7.3531e-02, 3.9064e-02, -8.9986e-03, 1.1255e-03, -7.9648e-05, 3.0099e-06, -4.7245e-08),
    15: (-11.613, -2.6774e-02, 5.8123e-03, -5.2214e-04, 1.7037e-05, -1.1261e-06, 1.5125e-07, -5.3139e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10901183B2/embodiment-8")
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
