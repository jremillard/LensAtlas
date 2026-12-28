"""US11774713B2/example-4: miniature camera lens, 9 elements, 5.86 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.86 / 2
HALF_FIELD = 38.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.53, 0.805, (1.5443, 55.9)),  # 1: stop
    (29.731, 0.061, None),
    (5.151, 0.312, (1.6707, 19.2)),
    (3.161, 0.219, None),
    (5.393, 0.25, (1.6707, 19.2)),  # 5
    (4.902, 0.365, None),
    (189.535, 0.3, (1.5443, 55.9)),
    (42.368, 0.03, None),
    (29.132, 0.379, (1.5443, 55.9)),
    (-19.264, 0.39, None),  # 10
    (1271.897, 0.396, (1.5443, 55.9)),
    (52.379, 0.165, None),
    (-3.059, 0.25, (1.6707, 19.2)),
    (-3.025, 0.03, None),
    (4.354, 0.743, (1.5443, 55.9)),  # 15
    (12.072, 0.678, None),
    (128.811, 0.912, (1.5443, 55.9)),
    (2.788, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.453, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2299, -5.35e-04, -4.865e-04, 5.749e-04, -5.696e-04, 2.032e-04, -1.314e-05, -1e-05),
    2: (0.0, -1.785e-02, 2.237e-02, -1.427e-02, 4.936e-03, -7.523e-04, -4.166e-05, 1.66e-05),
    3: (-17.92, -2.272e-02, 2.356e-02, -1.354e-02, 4.909e-03, -9.39e-04, 1.763e-04, -2.667e-05),
    4: (-11.53, 2.111e-02, -1.45e-02, 1.157e-02, -5.459e-03, 2.056e-03, -3.866e-04, 1.785e-04),
    5: (0.0, -5.403e-03, -1.935e-03, 5.235e-04, 3.578e-04, 1.499e-04, 1.314e-04, 1.28e-06),
    6: (0.0, -4.776e-03, 1.015e-04, 7.581e-04, 3.82e-04, 1.756e-04, 4.287e-05, -2.284e-05),
    7: (0.0, -1.771e-02, -1.118e-02, 2.232e-04, -1.347e-04, 4.18e-04, 1.34e-04, -2.559e-05),
    8: (0.0, -1.104e-02, -1.233e-02, -1.194e-03, 3.061e-04, 1.997e-04, 7.777e-05, -7.699e-05),
    9: (0.0, -1.828e-02, -2.536e-03, 1.514e-03, 8.935e-05, 5.248e-05, -8.422e-07, -3.091e-05),
    10: (0.0, -3.625e-02, -1.797e-04, 1.458e-03, 5.126e-04, 5.902e-05, -4.202e-05, 9.584e-07),
    11: (0.0, -4.428e-02, -7.922e-04, -2.418e-03, 2.473e-05, 3.136e-04, 3.741e-06, -1.846e-05),
    12: (0.0, -6.702e-02, 1.023e-02, -2.176e-03, -1.304e-03, 1.125e-03, -2.689e-04, 2.112e-05),
    13: (0.6583, -8.447e-03, 2.114e-02, -1.227e-02, 4.156e-03, -6.794e-04, 2.95e-05, 2.383e-06),
    14: (-3.274, -1.553e-02, 1.593e-02, -8.507e-03, 2.349e-03, -3.061e-04, 1.683e-05, -4.356e-07),
    15: (0.0, -2.671e-02, 7.579e-04, -1.326e-03, 3.198e-04, -5.32e-05, 5.566e-06, -3.865e-07),
    16: (0.0, -5.475e-03, -7.551e-04, -5.181e-04, 1.134e-04, -8.081e-06, -3.427e-08, 2.339e-08),
    17: (0.0, -6.991e-02, 1.524e-02, -1.781e-03, 1.448e-04, -8.457e-06, 3.139e-07, -5.42e-09),
    18: (-4.507, -4.529e-02, 1.155e-02, -2.091e-03, 2.37e-04, -1.594e-05, 5.79e-07, -8.706e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774713B2/example-4")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
