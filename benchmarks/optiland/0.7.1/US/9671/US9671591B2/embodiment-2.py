"""US9671591B2/embodiment-2: miniature camera lens, 7 elements, 4.65 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.65 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.96, 0.42, (1.514, 56.8)),
    (3.307, 0.084, None),
    (6.63, 0.278, (1.544, 55.9)),
    (49.712, 0.056, None),  # 5
    (2.444, 0.416, (1.544, 55.9)),
    (2.363, 0.16, None),
    (7.569, 0.563, (1.544, 55.9)),
    (-3.8, 0.123, None),
    (-2.969, 0.528, (1.639, 23.5)),  # 10
    (82.403, 0.231, None),
    (9.51, 1.25, (1.53, 55.8)),
    (-1.815, 0.591, None),
    (-7.522, 0.6, (1.514, 56.8)),
    (1.898, 0.84, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.166, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.0939, -2.0747e-02, 2.094e-02, -9.3997e-03, -1.2853e-02, 1.605e-02, -5.5323e-03),
    3: (-20.905, -1.0411e-01, 4.2868e-02, -1.1417e-02, -3.2821e-03, 1.6226e-02, -8.0878e-03),
    4: (0.0, -1.4083e-01, 9.7817e-02, -3.8791e-02, 5.175e-03, 1.068e-02, -5.4479e-03),
    5: (-1.0, -1.4779e-02, 2.6894e-02, -2.7733e-02, 9.4238e-03, -2.3576e-03, 5.2035e-04),
    6: (-3.2092, -2.0131e-02, -1.6975e-02, -2.6216e-03, -2.8438e-03, 0.0, 0.0),
    7: (-1.9526, -5.4365e-02, 5.4301e-03, -1.0637e-02, -3.5097e-04, 0.0, 0.0),
    8: (-20.0, -2.3983e-02, -5.4118e-03, 1.3182e-03, -1.9507e-03, -9.7462e-04, 6.4967e-04),
    9: (-20.0, 1.4025e-02, -4.8831e-02, 7.8545e-03, 9.6945e-04, 7.6967e-05, 2.1061e-04),
    10: (-0.48158, 9.6309e-02, -1.1749e-01, 6.8594e-02, -2.7529e-02, 8.2703e-03, -1.0879e-03),
    11: (-1.0, 1.0726e-02, -3.1344e-02, 2.1783e-02, -7.2931e-03, 1.6429e-03, -1.8773e-04),
    12: (5.7184, -3.9919e-02, 1.3514e-02, -6.3259e-03, 1.1799e-03, 8.7374e-05, -3.5512e-05),
    13: (-3.6113, -2.0581e-02, -3.9567e-03, 6.5876e-03, -2.4765e-03, 3.523e-04, -8.3722e-06),
    14: (-1.1322, -4.2234e-02, -1.5286e-02, 1.5168e-02, -4.7729e-03, 6.7202e-04, -3.4864e-05),
    15: (-4.1978, -4.154e-02, 8.4931e-03, -9.7493e-04, 4.2854e-05, 3.8335e-07, -5.8223e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671591B2/embodiment-2")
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
