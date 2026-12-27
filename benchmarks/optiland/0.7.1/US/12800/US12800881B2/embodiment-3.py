"""US12800881B2/embodiment-3: wide-angle lens, 6 elements, 3.11 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.11 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.6802, 1.564, (1.553, 37.4)),  # 1
    (11.9133, 1.968, None),
    (INF, 0.082, None),  # 3: stop
    (19.992, 1.211, (1.526, 56)),
    (-3.2733, 0.05, None),  # 5
    (-4.7217, 0.308, (1.616, 23.5)),
    (-10.2157, 0.425, None),
    (-28.7957, 1.848, (1.54, 44.8)),
    (5.8592, 0.056, None),
    (3.8021, 1.89, (1.535, 56)),  # 10
    (-2.8138, -1.225, None),
    (INF, 1.276, None),
    (1.9704, 0.742, (1.594, 26)),
    (1.4143, 2.599, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.371, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.735536, 2.23396e-02, -3.10497e-03, 4.06338e-04, -3.79832e-05, 2.33315e-06, -8.29109e-08, 1.29652e-09),
    2: (-89.9631, 3.78948e-02, -3.58393e-03, 6.20929e-04, -5.48482e-05, 2.94249e-05, -4.74837e-06, 0.0),
    4: (-87.7243, 1.39641e-03, -3.40759e-03, 1.00308e-03, -8.7489e-04, 0.0, 0.0, 0.0),
    5: (-2.28345, -2.56082e-02, 1.30281e-02, -1.13855e-02, 3.49651e-03, -4.20761e-04, 0.0, 0.0),
    6: (-21.8488, -6.82002e-02, 4.0669e-02, -1.72261e-02, 3.94738e-03, -3.29759e-04, 0.0, 0.0),
    7: (-60.1955, -4.22546e-02, 2.62477e-02, -5.67238e-03, 6.04319e-04, -2.68562e-05, 0.0, 0.0),
    8: (-78.0951, -2.36691e-02, 9.60861e-03, -1.45466e-03, 1.09222e-04, -3.41421e-06, 0.0, 0.0),
    9: (0.887055, -9.42282e-02, 2.76051e-02, -6.12267e-03, 8.92676e-04, -8.34898e-05, 4.60902e-06, -1.12732e-07),
    10: (-1.12777, -6.25803e-02, 2.12906e-02, -4.78561e-03, 6.84905e-04, -6.27857e-05, 3.23863e-06, -6.81401e-08),
    11: (-0.492415, 3.30394e-02, -7.6409e-03, 1.75958e-03, -2.85567e-04, 2.75308e-05, -1.45259e-06, 3.32405e-08),
    13: (-1.98842, -1.22876e-03, -2.01996e-03, 2.25695e-04, -2.00576e-05, 8.2738e-07, 3.51215e-08, -2.4618e-09),
    14: (-2.81136, 1.4811e-02, -5.6298e-03, 8.65684e-04, -8.60135e-05, 5.62512e-06, -2.26734e-07, 4.29764e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-3")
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
