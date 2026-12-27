"""US8537472B2/embodiment-7: miniature camera lens, 5 elements, 3.77 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.77 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.84168, 0.381, (1.514, 56.8)),
    (8.5579, 0.752, None),
    (-2.26349, 0.277, (1.633, 23.4)),
    (-34.49, 0.076, None),  # 5
    (3.4811, 0.668, (1.535, 56.3)),
    (35.2298, 0.241, None),
    (-100.0, 1.0, (1.53, 55.8)),
    (-0.91138, 0.115, None),
    (9.4548, 0.554, (1.53, 55.8)),  # 10
    (0.80823, 0.8, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.99394, -3.53284e-02, -2.61016e-02, -7.20449e-02, 9.84288e-02, -1.3775e-01, -2.8661e-02),
    3: (-1.0, -1.45377e-02, -2.17183e-02, -8.3527e-02, 1.24146e-01, -1.72628e-01, -1.72989e-03),
    4: (-5.616, -9.9664e-02, -5.56686e-02, -3.56608e-02, 4.01682e-02, -6.96351e-02, 2.59788e-03),
    5: (-20.0, -5.92327e-02, 1.01147e-03, 1.49412e-02, -1.34768e-02, 2.33013e-03, 2.32343e-03),
    6: (-20.0, -4.98564e-02, -8.12166e-03, 1.66372e-02, -1.37752e-02, 3.06249e-03, 2.5175e-04),
    7: (-20.0, -5.51582e-02, -2.99425e-02, 1.11597e-02, -1.57212e-03, -2.40801e-04, 0.0),
    8: (3.0, -3.05034e-02, 8.96917e-03, -1.80968e-02, 1.51277e-02, -4.24129e-03, 4.04194e-04),
    9: (-3.76398, -6.01831e-02, 3.16412e-02, -1.12687e-02, 3.85133e-03, -3.37919e-04, -2.0035e-05),
    10: (-1.0, -6.60647e-02, 7.58942e-04, 1.40748e-03, -2.99472e-04, 7.43205e-05, -4.25822e-06),
    11: (-4.38496, -3.88346e-02, 7.01691e-03, -1.1026e-03, 9.78561e-05, -4.30523e-06, -4.47349e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8537472B2/embodiment-7")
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
