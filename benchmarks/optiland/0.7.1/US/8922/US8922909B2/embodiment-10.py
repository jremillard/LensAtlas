"""US8922909B2/embodiment-10: miniature camera lens, 5 elements, 3.81 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.81 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.988, 0.413, (1.572, 58.6)),  # 1
    (6.804, 0.052, None),
    (INF, 0.03, None),  # 3: stop
    (1.498, 0.24, (1.64, 23.3)),
    (1.09, 0.312, None),  # 5
    (9.644, 0.465, (1.572, 58.6)),
    (-2.632, 0.631, None),
    (-0.508, 0.333, (1.64, 23.3)),
    (-0.811, 0.03, None),
    (2.441, 1.117, (1.535, 55.7)),  # 10
    (-79.758, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.774, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.79476, -6.5216e-03, -8.794e-03, -2.9802e-02, -6.3542e-02, 1.868e-01, -2.1139e-01, 7.1408e-02),
    2: (0.0, -4.557e-02, 7.8552e-02, -4.3003e-02, -1.8949e-01, 2.0324e-01, -1.3683e-01, 9.4834e-02),
    4: (-8.1799, 4.0284e-02, -5.072e-02, 1.5812e-02, 8.73e-02, -1.0255e-01, -2.5787e-01, 3.0685e-01),
    5: (-3.854, 6.6043e-02, 2.0801e-02, -3.9922e-01, 1.5393e+00, -2.9222e+00, 2.7166e+00, -9.8032e-01),
    6: (3.0, -2.6383e-02, -5.0133e-03, 6.4172e-02, -2.8438e-02, -1.5467e-01, 3.9717e-01, -2.0493e-01),
    7: (2.8026, 1.2618e-02, -1.3318e-01, 4.527e-01, -6.878e-01, 6.1499e-01, -2.2653e-01, 4.733e-02),
    8: (-1.8353, -2.4054e-01, 2.788e-01, -1.0997e-02, -3.2387e-02, 1.3339e-03, 1.8217e-02, -1.5173e-02),
    9: (-0.76892, 1.2256e-01, 3.9438e-02, 3.2783e-02, -1.6683e-03, -4.9853e-03, -1.681e-03, 5.7218e-04),
    10: (-25.918, -1.0017e-01, 5.5018e-02, -3.0403e-02, 1.0473e-02, -1.6273e-03, 7.499e-05, 1.8567e-06),
    11: (-1.0, -4.7422e-02, 8.4223e-03, -2.6272e-03, 4.5083e-04, -2.319e-05, -1.1365e-05, 1.8555e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-10")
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
