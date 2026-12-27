"""US8508863B2/embodiment-7: miniature camera lens, 4 elements, 2.11 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.11 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.003, None),  # 1: stop
    (2.25474, 0.608, (1.544, 55.9)),
    (-4.033, 0.224, None),
    (-2.93604, 0.257, (1.64, 23.3)),
    (10.3093, 0.171, None),  # 5
    (-2.74315, 0.729, (1.544, 55.9)),
    (-0.76245, 0.05, None),
    (0.82146, 0.345, (1.64, 23.3)),
    (0.5071, 0.6, None),
    (INF, 0.21, (1.516, 64.1)),  # 10
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.18906e-02, -1.10117e-01, 2.90118e-01, -1.16965e+00, 0.0, 0.0, 0.0),
    3: (1.0, -2.69016e-01, -2.12778e-01, 3.75035e-01, -7.47006e-01, 3.65807e-01, 0.0, 0.0),
    4: (1.0, -7.32224e-01, 1.99377e-01, 3.33787e-02, -2.60534e-01, 0.0, 0.0, 0.0),
    5: (-56.7407, -3.7136e-01, 3.47303e-01, -2.31666e-01, -8.55759e-02, 7.95842e-02, 0.0, 0.0),
    6: (-5.20512, 4.29941e-01, -1.96446e+00, 5.87768e+00, -1.174e+01, 1.39559e+01, -9.15118e+00, 2.51867e+00),
    7: (-2.81477, -2.23265e-01, 4.92228e-02, 8.74707e-02, -9.28397e-02, -9.45564e-03, 2.84498e-02, -7.53843e-03),
    8: (-2.83324, -2.22591e-01, 7.90267e-02, -4.93118e-03, -1.15466e-02, -1.66726e-02, 2.3704e-02, 0.0),
    9: (-2.68254, -1.82116e-01, 7.88176e-02, 6.59884e-03, -5.47656e-02, 4.27195e-02, -1.41052e-02, 1.71068e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8508863B2/embodiment-7")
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
