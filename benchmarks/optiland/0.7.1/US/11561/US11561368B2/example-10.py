"""US11561368B2/example-10: miniature camera lens, 9 elements, 5.7 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.7 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.38, 0.578, (1.5443, 55.9)),  # 1: stop
    (2.402, 0.076, None),
    (2.504, 0.599, (1.5443, 55.9)),
    (-1592.987, 0.03, None),
    (8.815, 0.25, (1.6707, 19.2)),  # 5
    (3.609, 0.403, None),
    (12.722, 0.464, (1.5443, 55.9)),
    (-85.067, 0.086, None),
    (-20.557, 0.299, (1.5443, 55.9)),
    (-33.584, 0.36, None),  # 10
    (-4.98, 0.26, (1.5443, 55.9)),
    (-4.015, 0.029, None),
    (-15.194, 0.633, (1.5443, 55.9)),
    (-21.361, 0.039, None),
    (6.689, 0.617, (1.6707, 19.2)),  # 15
    (5.723, 0.27, None),
    (3.198, 0.904, (1.5443, 55.9)),
    (2.04, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.71, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8335, -9.484e-05, 5.432e-03, -8.651e-03, 7.21e-03, -3.551e-03, 8.125e-04, -7.439e-05),
    2: (-2.595, -2.87e-02, -9.234e-03, -5.918e-04, 1.199e-03, -2.39e-04, 6.502e-04, -2.093e-04),
    3: (-0.0354, -4.807e-02, -1.464e-02, 2.491e-03, 4.299e-04, 1.772e-03, -2.97e-04, -4.786e-05),
    4: (0.0, 4.213e-03, -1.021e-02, 9.899e-04, 3.816e-03, -2.009e-03, 2.868e-04, 9.334e-05),
    5: (-1.223, 4.322e-03, 6.242e-03, -8.969e-03, 4.606e-03, -3.403e-03, 1.778e-03, -2.979e-04),
    6: (-1.178, -4.071e-04, 1.223e-02, -6.969e-03, -3.676e-04, 1.142e-03, 2.517e-04, -1.531e-04),
    7: (71.59, -1.854e-02, -1.567e-02, 9.065e-03, -4.508e-03, -1.398e-03, 1.472e-03, -3.449e-04),
    8: (0.0, -3.975e-02, -1.349e-02, 6.433e-04, -5.141e-04, 9.161e-04, -1.165e-04, -3.892e-05),
    9: (0.0, -6.415e-02, 2.736e-03, 7.452e-04, 2.443e-03, -3.406e-04, 5.362e-05, -2.67e-05),
    10: (0.0, -4.763e-02, -1.158e-02, 1.781e-02, -7.883e-03, 1.959e-03, -2.358e-04, 2.18e-05),
    11: (0.0, -5.862e-02, 3.01e-03, -5.771e-04, 2.052e-03, -3.402e-04, 7.71e-05, -1.424e-05),
    12: (0.0, -3.577e-02, -1.199e-02, 1.878e-02, -7.853e-03, 1.814e-03, -2.303e-04, 1.617e-05),
    13: (0.0, 1.469e-02, -1.688e-02, 5.952e-03, -2.081e-03, 4.637e-04, -7.96e-05, 4.52e-06),
    14: (0.0, 1.145e-02, -1.217e-02, -2.041e-05, 1.177e-03, -2.679e-04, 2.05e-05, -5.412e-07),
    15: (0.0, 3.38e-03, -2.408e-02, 9.011e-03, -2.017e-03, 2.878e-04, -2.214e-05, 4.122e-07),
    16: (-3.045, -1.059e-02, -1.104e-02, 4.272e-03, -8.284e-04, 9.094e-05, -5.226e-06, 1.112e-07),
    17: (-13.22, -5.25e-02, -3.831e-03, 3.762e-03, -6.164e-04, 4.571e-05, -1.619e-06, 2.214e-08),
    18: (-4.923, -3.597e-02, 6.069e-03, -6.976e-04, 5.341e-05, -2.483e-06, 6.027e-08, -5.541e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-10")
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
