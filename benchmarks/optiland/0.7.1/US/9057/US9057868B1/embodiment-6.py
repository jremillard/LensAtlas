"""US9057868B1/embodiment-6: miniature camera lens, 5 elements, 2.96 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.96 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.22, 0.42, (1.544, 56.5)),
    (26.14, 0.27, None),
    (5.34, 0.23, (1.642, 22)),
    (2.35, 0.12, None),  # 5
    (2.8, 0.38, (1.544, 56.5)),
    (4.73, 0.35, None),
    (-2.91, 0.57, (1.544, 56.5)),
    (-0.79, 0.03, None),
    (2.05, 0.52, (1.544, 56.5)),  # 10
    (0.67, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.0575, 1.2719e-02, -7.6617e-02, -4.2843e-03, -9.1368e-02, 1.4771e-02, -1.5473e-02, 0.0, 0.0),
    3: (90.0, -1.1354e-01, -8.7853e-02, -3.8701e-02, 1.1762e-01, -1.7923e-01, 8.5673e-02, 0.0, 0.0),
    4: (21.232, -1.8161e-01, 2.1847e-02, -1.7206e-01, 1.196e-01, 2.1941e-01, -1.6986e-01, 0.0, 0.0),
    5: (-23.131, 1.9359e-02, -5.1111e-02, 4.9591e-03, 2.7854e-02, -7.8211e-03, -3.2832e-03, 0.0, 0.0),
    6: (-16.972, -1.1475e-01, 7.8135e-02, -6.5586e-03, -1.7908e-02, -1.5903e-02, 1.7365e-02, 0.0, 0.0),
    7: (-6.3411, -9.5257e-02, -1.5672e-02, -1.9896e-02, 1.0331e-03, -2.1161e-03, 8.3936e-03, 0.0, 0.0),
    8: (4.3311, 1.6972e-01, -6.5162e-02, 2.3824e-02, -1.8119e-02, -2.552e-05, 6.4003e-03, -8.4688e-04, 0.0),
    9: (-3.456, -7.4748e-02, 7.6037e-02, -5.5904e-03, 5.2673e-03, -1.7747e-03, -2.6065e-03, 7.8265e-04, 0.0),
    10: (-8.4886, -1.0877e-01, 1.9405e-02, -3.767e-04, 1.1402e-03, -3.4071e-04, -2.7917e-05, 1.8316e-05, -1.7362e-06),
    11: (-4.4307, -8.2872e-02, 3.232e-02, -1.0473e-02, 2.0488e-03, -1.5679e-04, -2.2865e-05, 6.0687e-06, -3.8863e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9057868B1/embodiment-6")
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
