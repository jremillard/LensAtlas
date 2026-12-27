"""US8405755B2/embodiment-3: miniature camera lens, 4 elements, 3.08 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.08 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.028, None),  # 1: stop
    (1.58545, 0.501, (1.53, 55.8)),
    (-18.4162, 0.573, None),
    (-0.89091, 0.309, (1.632, 23.4)),
    (-2.13532, 0.1, None),  # 5
    (4.3104, 0.674, (1.53, 55.8)),
    (-2.53232, 0.176, None),
    (0.94954, 0.394, (1.53, 55.8)),
    (0.7415, 0.55, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.13, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.96182, -1.35894e-02, -2.50349e-01, 9.93674e-01, -3.3905e+00, 2.23286e+00, 5.84747e+00, -1.30277e+01),
    3: (0.0, -1.64202e-01, -1.38641e-01, -3.65356e-01, 7.58137e-01, -2.08728e+00, 2.47794e+00, -2.59358e+00),
    4: (-4.47015, -8.90354e-01, 1.88836e+00, -3.61231e+00, 5.85314e+00, -5.91359e+00, 4.30698e+00, -2.81335e+00),
    5: (0.0, -3.02958e-01, 9.17413e-01, -1.37783e+00, 1.83475e+00, -1.44482e+00, 6.4393e-01, -1.46605e-01),
    6: (5.45995, -7.18824e-02, 1.34612e-01, -1.47122e-01, 6.26038e-02, 2.10354e-03, -9.79566e-03, 2.12813e-03),
    7: (0.0, 6.36671e-02, 4.03373e-02, -4.52628e-02, 9.93237e-03, 2.47722e-03, -7.06908e-04, -8.18869e-05),
    8: (-2.67293, -2.2526e-01, 1.22742e-01, -5.83038e-02, 1.83882e-02, -2.78382e-03, 1.44858e-04, 1.48342e-06),
    9: (-2.49671, -1.62265e-01, 7.46981e-02, -2.4853e-02, 3.05261e-03, 6.45337e-04, -2.49317e-04, 2.49209e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8405755B2/embodiment-3")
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
