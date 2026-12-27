"""US8675289B2/embodiment-12: miniature camera lens, 5 elements, 2.71 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.71 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.084, None),  # 1: stop
    (1.54163, 0.653, (1.53, 55.8)),
    (-5.4872, 0.193, None),
    (-2.16779, 0.22, (1.632, 23.4)),
    (-33.7323, 0.155, None),  # 5
    (-8.2249, 0.477, (1.53, 55.8)),
    (-0.82442, 0.225, None),
    (-0.62892, 0.334, (1.607, 26.6)),
    (-0.78559, 0.042, None),
    (18.8104, 0.645, (1.53, 55.8)),  # 10
    (1.21673, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.282, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.270846, -3.70977e-02, -1.55611e-01, 4.38861e-01, -7.85688e-01, -1.10184e+00, 8.55185e-02, 0.0),
    3: (16.319, -2.82166e-01, -3.0827e-01, 2.43126e-01, -2.42846e-01, -3.22216e-02, -1.22676e-01, 0.0),
    4: (3.58687, -6.63548e-01, 8.77778e-01, -8.98718e-01, 1.10037e+00, -1.00783e-01, 7.84949e-02, 0.0),
    5: (20.0, -3.16595e-01, 4.65972e-01, -2.69993e-01, 2.02769e-01, -6.55537e-02, 4.88975e-02, 0.0),
    6: (18.0845, 4.69327e-02, -3.33287e-01, 4.96787e-01, 3.17823e-02, -1.69026e+00, 2.96067e+00, -1.77202e+00),
    7: (-0.42985, 2.87842e-01, -2.48538e-02, 3.76979e-02, 6.80149e-01, -5.15444e-01, 3.60367e-02, 0.0),
    8: (-0.939176, 2.14938e-01, -2.85728e-01, 1.17665e+00, -1.42442e+00, 4.77988e-01, 5.56508e-01, -3.8487e-01),
    9: (-0.549475, 1.48974e-01, 7.53822e-02, 1.66734e-02, 6.54607e-02, -5.52946e-02, -2.36456e-02, 5.69169e-02),
    10: (1.0, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-5.51572, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-12")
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
