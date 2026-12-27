"""US12775150B2/embodiment-12: wide-angle lens, 6 elements, 2.04 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.04 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.2929, 0.6, (1.64, 60.2)),  # 1
    (2.2139, 1.627, None),
    (-2.9845, 0.916, (1.544, 56)),
    (-1.3155, 0.052, None),
    (1.6024, 0.409, (1.669, 19.5)),  # 5
    (1.0107, 0.256, None),
    (INF, -0.065, None),  # 7: stop
    (1.9225, 0.912, (1.544, 56)),
    (-2.2222, 0.054, None),
    (5.9303, 0.32, (1.65, 21.8)),  # 10
    (3.2111, 0.309, None),
    (INF, 0.496, None),
    (-24.8139, 0.454, (1.562, 44.6)),
    (3.9159, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.166, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.363002, -4.13066e-03, 2.50953e-03, -5.05745e-04, 4.13865e-05, -1.25395e-06, 1.09258e-08, 0.0, 0.0, 0.0),
    2: (0.159724, -4.90417e-04, 5.88036e-03, 2.21218e-03, -1.8644e-03, 1.00594e-03, -2.3331e-04, 0.0, 0.0, 0.0),
    3: (-2.17662, -1.4971e-02, 1.51919e-02, -1.46231e-02, 6.37616e-03, -1.68889e-03, 2.20363e-04, 0.0, 0.0, 0.0),
    4: (-6.35133, -3.23994e-02, 1.04073e-02, -5.15852e-03, 2.77688e-03, -1.03905e-03, 1.71426e-04, 0.0, 0.0, 0.0),
    5: (-5.98867, 1.01104e-01, -3.6143e-02, -1.1509e-01, 3.37161e-02, 6.0533e-02, -5.65437e-02, 0.0, 0.0, 0.0),
    6: (-0.339177, -5.27462e-01, 1.00396e+00, -1.28146e+00, -2.88039e+00, 1.36136e+01, -2.14772e+01, 1.43831e+01, -2.68517e+00, 0.0),
    8: (1.17139, -8.93271e-03, 1.93261e-01, -5.28918e-01, 7.06493e-01, -6.0785e-01, 2.15713e-01, 0.0, 0.0, 0.0),
    9: (0.386785, -4.73339e-01, 1.76017e+00, -4.06765e+00, 5.55262e+00, -4.1416e+00, 1.27321e+00, 0.0, 0.0, 0.0),
    10: (-49.2633, -6.72365e-01, 1.82722e+00, -4.52353e+00, 6.82323e+00, -6.1261e+00, 2.65602e+00, -2.78047e-01, 0.0, 0.0),
    11: (-37.18, -5.61917e-02, -7.3024e-02, 5.13188e-01, -1.08173e+00, 1.22299e+00, -6.69234e-01, 1.38626e-01, 0.0, 0.0),
    13: (-68.6005, -1.80776e-01, 1.94897e-01, -4.56706e-01, 7.49512e-01, -7.15072e-01, 3.91677e-01, -1.16834e-01, 1.66728e-02, -7.78315e-04),
    14: (1.21955, -1.66954e-01, 1.09941e-01, -1.38844e-01, 1.43485e-01, -9.89684e-02, 4.39979e-02, -1.22667e-02, 1.9553e-03, -1.34574e-04),
}  # fmt: skip

ELEMENTS = {2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-12")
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
