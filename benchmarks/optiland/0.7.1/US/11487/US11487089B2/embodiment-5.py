"""US11487089B2/embodiment-5: miniature camera lens, 5 elements, 3.04 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.04 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.233, None),  # 1: stop
    (1.033, 0.39, (1.545, 56.1)),
    (3.369, 0.068, None),
    (100.0, 0.18, (1.669, 19.5)),
    (5.761, 0.102, None),  # 5
    (INF, 0.099, None),
    (41.424, 0.212, (1.669, 19.5)),
    (11.93, 0.129, None),
    (INF, 0.273, None),
    (-17.06, 0.33, (1.566, 37.4)),  # 10
    (-2.293, 0.286, None),
    (2.32, 0.436, (1.544, 56)),
    (1.006, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.426, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -4.7614e-02, 4.4401e-01, -2.6969e+00, 7.3597e+00, -1.0776e+01, 4.5511e+00, 0.0, 0.0, 0.0),
    3: (0.0, -2.9034e-01, 3.4979e-01, -1.051e+00, 5.2993e+00, -1.0793e+01, 5.4081e+00, 0.0, 0.0, 0.0),
    4: (0.0, -3.2187e-01, 1.945e+00, -4.9909e+00, 1.4794e+01, -2.3354e+01, 1.3503e+01, 0.0, 0.0, 0.0),
    5: (0.0, -6.1645e-02, 4.1319e-02, 1.1957e+01, -6.294e+01, 1.5533e+02, -1.4862e+02, 0.0, 0.0, 0.0),
    7: (0.0, -4.8179e-01, -2.876e+00, 3.917e+01, -3.0149e+02, 1.4542e+03, -4.259e+03, 6.9045e+03, -4.7587e+03, 0.0),
    8: (0.0, -3.5773e-01, -9.7849e-01, 8.1152e+00, -3.3335e+01, 8.5109e+01, -1.2942e+02, 1.1147e+02, -4.5848e+01, 5.0001e+00),
    10: (0.0, 2.4148e-01, -1.0819e+00, 2.9794e+00, -6.0105e+00, 8.3455e+00, -7.753e+00, 4.4435e+00, -1.3832e+00, 1.7675e-01),
    11: (-1.0, 1.428e-01, -4.841e-01, 1.1076e+00, -1.1134e+00, 4.3573e-01, 6.2756e-02, -1.1597e-01, 3.7838e-02, -4.169e-03),
    12: (0.0, -6.4541e-01, 1.055e-01, 5.1678e-01, -5.4523e-01, 2.7153e-01, -7.8738e-02, 1.3601e-02, -1.301e-03, 5.3103e-05),
    13: (-1.0, -7.1599e-01, 6.7686e-01, -5.1406e-01, 2.8755e-01, -1.1263e-01, 2.945e-02, -4.8541e-03, 4.5486e-04, -1.8462e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
