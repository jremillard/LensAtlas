"""US9405100B2/embodiment-11: miniature camera lens, 6 elements, 3.58 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.58 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.784, 0.388, (1.535, 56.3)),  # 1
    (9.697, 0.05, None),
    (INF, 0.235, None),  # 3: stop
    (34.444, 0.25, (1.65, 21.4)),
    (3.88, 0.191, None),  # 5
    (3.11, 0.43, (1.535, 56.3)),
    (5.185, 0.295, None),
    (-3.224, 0.47, (1.544, 55.9)),
    (-1.191, 0.131, None),
    (-3.69, 0.694, (1.614, 25.6)),  # 10
    (-4.341, 0.283, None),
    (2.689, 0.517, (1.614, 25.6)),
    (1.018, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.257, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.07647, 7.1731e-03, 4.4148e-02, 5.9718e-02, -5.2513e-01, 9.3889e-01, -6.4751e-01, 0.0),
    2: (31.937, 1.2153e-02, 6.8468e-02, -3.991e-01, 7.2459e-01, -8.8725e-01, 2.6447e-01, 0.0),
    4: (-50.0, -2.3455e-02, 2.4633e-01, -1.0863e+00, 2.1056e+00, -2.6876e+00, 1.2659e+00, 0.0),
    5: (-25.519, -5.4475e-02, 4.19e-01, -1.0778e+00, 1.7171e+00, -1.7284e+00, 7.3759e-01, 0.0),
    6: (-12.297, -2.3603e-01, 2.5919e-01, -4.6874e-01, 6.1983e-01, -4.8001e-01, 1.5835e-01, 0.0),
    7: (-19.347, -1.5498e-01, -4.0139e-02, 2.297e-02, -9.105e-03, -2.9391e-04, 0.0, 0.0),
    8: (-1.4331, -4.5095e-02, -9.974e-02, -1.0534e-02, 2.5445e-01, -1.8191e-01, 3.6895e-02, 0.0),
    9: (-1.0, 8.0598e-02, -1.8572e-01, 1.2581e-01, 2.4461e-02, -1.9951e-02, -6.4052e-05, 0.0),
    10: (-83.901, -1.6846e-03, -3.6514e-03, 5.1537e-04, -4.5088e-03, 5.8669e-04, 0.0, 0.0),
    11: (-26.945, 6.7393e-03, -6.8024e-03, -1.7253e-03, 8.2334e-04, -5.6815e-05, 0.0, 0.0),
    12: (-34.415, -1.6535e-01, -1.3688e-02, 9.9446e-02, -7.7462e-02, 2.7782e-02, -4.7393e-03, 3.1108e-04),
    13: (-4.3565, -1.4409e-01, 7.9199e-02, -2.9673e-02, 7.2665e-03, -1.2029e-03, 1.2052e-04, -5.2565e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-11")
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
