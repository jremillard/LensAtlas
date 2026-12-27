"""US8675289B2/embodiment-11: miniature camera lens, 5 elements, 2.69 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.69 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.084, None),  # 1: stop
    (1.49175, 0.534, (1.53, 55.8)),
    (-45.7322, 0.269, None),
    (-5.5258, 0.22, (1.632, 23.4)),
    (3.1957, 0.051, None),  # 5
    (5.6216, 0.546, (1.53, 55.8)),
    (-0.98878, 0.272, None),
    (-0.674, 0.31, (1.614, 25.6)),
    (-0.80486, 0.053, None),
    (-22.9885, 0.795, (1.53, 55.8)),  # 10
    (1.49145, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.178, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36106, -4.43661e-02, 4.27146e-02, -1.21829e-01, 8.26566e-02, -1.10184e+00, 8.55185e-02, 0.0),
    3: (20.0, -1.15179e-01, -3.26615e-01, 6.27819e-01, -1.16115e+00, -3.28612e-02, -1.22676e-01, 0.0),
    4: (4.89019, -6.15468e-01, 9.01991e-01, -1.07892e+00, 1.59134e-01, -1.0465e-01, 7.84949e-02, 0.0),
    5: (-37.785, -3.3327e-01, 4.28779e-01, -4.2524e-01, -6.1036e-03, -6.54936e-02, 4.88201e-02, 0.0),
    6: (20.0, -6.9144e-02, -2.32924e-01, 4.81925e-01, -2.33129e-01, -1.68997e+00, 2.96101e+00, -1.7716e+00),
    7: (-0.115418, 1.61626e-01, -3.55035e-03, 7.39e-03, 6.567e-01, -4.95949e-01, -8.97857e-03, 0.0),
    8: (-0.817305, 4.1509e-02, -2.36569e-01, 1.24919e+00, -1.34638e+00, 5.04166e-01, 3.95601e-01, -4.21114e-01),
    9: (-0.537748, 5.65227e-02, 7.11105e-02, 8.04424e-02, 9.27795e-02, -6.4795e-02, -4.45212e-02, 5.20915e-02),
    10: (-20.0, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-5.37873, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-11")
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
