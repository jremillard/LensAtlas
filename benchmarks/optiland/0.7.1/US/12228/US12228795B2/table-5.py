"""US12228795B2/table-5: miniature camera lens, 7 elements, 5.05 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.9099, 0.682, (1.546, 56)),  # 1: stop
    (6.98, 0.089, None),
    (6.1887, 0.2, (1.679, 19.2)),
    (3.715, 0.257, None),
    (20.2062, 0.319, (1.537, 55.7)),  # 5
    (-21.9351, 0.299, None),
    (-24.8862, 0.246, (1.679, 19.2)),
    (38.0041, 0.372, None),
    (5.0941, 0.24, (1.641, 24)),
    (3.6229, 0.354, None),  # 10
    (7.1297, 0.747, (1.57, 37.4)),
    (-2.9, 0.534, None),
    (-16.8606, 0.38, (1.537, 55.7)),
    (1.7878, 0.225, None),
    (INF, 0.11, (1.519, 64.2)),  # 15
    (INF, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.09, 2.53e-02, 8.4e-02, -4.42e-01, 1.5e+00, -3.49e+00, 5.76e+00, -6.94e+00, 6.18e+00, -4.07e+00, 1.95e+00, -6.66e-01, 1.52e-01, -2.08e-02, 1.29e-03),
    2: (-52.6, -2.23e-02, 1.3e-01, -7.06e-01, 2.53e+00, -6.09e+00, 1.02e+01, -1.22e+01, 1.05e+01, -6.57e+00, 2.94e+00, -9.23e-01, 1.92e-01, -2.39e-02, 1.34e-03),
    3: (16.0, -4.46e-02, -2.93e-02, 7.89e-01, -4.72e+00, 1.73e+01, -4.22e+01, 7.14e+01, -8.5e+01, 7.17e+01, -4.25e+01, 1.73e+01, -4.61e+00, 7.21e-01, -5.03e-02),
    4: (6.77, -4.44e-02, 1.68e-01, -5.4e-01, -7.18e-01, 1.64e+01, -7.86e+01, 2.13e+02, -3.76e+02, 4.53e+02, -3.76e+02, 2.12e+02, -7.77e+01, 1.67e+01, -1.59e+00),
    5: (-1.0, -9.6e-03, -1.35e-02, -1.67e-01, 2.01e+00, -1.06e+01, 3.56e+01, -8.3e+01, 1.4e+02, -1.7e+02, 1.48e+02, -9e+01, 3.62e+01, -8.62e+00, 9.21e-01),
    6: (-1.0, -8.12e-03, -2.74e-01, 2.76e+00, -1.71e+01, 7.08e+01, -2.06e+02, 4.33e+02, -6.65e+02, 7.45e+02, -6.02e+02, 3.41e+02, -1.28e+02, 2.88e+01, -2.91e+00),
    7: (-1.0, -8.6e-02, -1.3e-01, 1.72e+00, -1.09e+01, 4.21e+01, -1.09e+02, 1.99e+02, -2.56e+02, 2.36e+02, -1.53e+02, 6.87e+01, -2.01e+01, 3.45e+00, -2.64e-01),
    8: (0.0, -1.12e-01, 2.22e-01, -1.18e+00, 5.31e+00, -1.73e+01, 3.93e+01, -6.35e+01, 7.34e+01, -6.08e+01, 3.58e+01, -1.46e+01, 3.91e+00, -6.19e-01, 4.37e-02),
    9: (-35.2, -1.77e-01, 9.42e-02, 3.25e-02, -6.85e-02, -3.24e-01, 1.22e+00, -2.11e+00, 2.31e+00, -1.73e+00, 8.96e-01, -3.18e-01, 7.36e-02, -1e-02, 6.03e-04),
    10: (0.0, -2.29e-01, 1.15e-01, -3.69e-03, -1.02e-01, 1.27e-01, -7.42e-02, 1.6e-02, 6.64e-03, -6.14e-03, 2.15e-03, -4.3e-04, 5.1e-05, -3.37e-06, 9.54e-08),
    11: (6.36, -2.73e-03, -4.52e-02, 6.47e-02, -6.5e-02, 4.14e-02, -1.76e-02, 4.97e-03, -9.05e-04, 1.02e-04, -6.39e-06, 1.72e-07, 0.0, 0.0, 0.0),
    12: (-14.5, 1.08e-02, -1.52e-02, 3.88e-02, -3.72e-02, 1.92e-02, -6.38e-03, 1.46e-03, -2.36e-04, 2.7e-05, -2.18e-06, 1.2e-07, -4.3e-09, 9.01e-11, -8.36e-13),
    13: (14.7, -1.95e-01, 1.25e-01, -5.34e-02, 1.66e-02, -3.78e-03, 6.34e-04, -7.89e-05, 7.34e-06, -5.1e-07, 2.61e-08, -9.65e-10, 2.44e-11, -3.78e-13, 2.72e-15),
    14: (-8.68, -1.16e-01, 7.73e-02, -3.98e-02, 1.53e-02, -4.36e-03, 9.22e-04, -1.44e-04, 1.64e-05, -1.38e-06, 8.34e-08, -3.55e-09, 1e-10, -1.69e-12, 1.29e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12228795B2/table-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
