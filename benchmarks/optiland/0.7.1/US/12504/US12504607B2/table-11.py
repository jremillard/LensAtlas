"""US12504607B2/table-11: miniature camera lens, 8 elements, 9.334 mm, f/1.7941. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.334 / 1.7941
HALF_FIELD = 40.45885

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.5389, 0.5651, (1.546, 56)),  # 1: stop
    (3.9835, 0.1213, None),
    (3.7155, 1.1672, (1.537, 55.7)),
    (23.2749, 0.0579, None),
    (15.0299, 0.28, (1.667, 20.4)),  # 5
    (5.9122, 0.3158, None),
    (9.1491, 0.4452, (1.537, 55.7)),
    (16.6063, 0.7885, None),
    (-23.4248, 0.5012, (1.667, 20.4)),
    (131.66, 0.4855, None),  # 10
    (89.0644, 0.6282, (1.644, 23.5)),
    (33.3967, 0.5268, None),
    (4.4961, 0.8207, (1.57, 37.4)),
    (121.552, 0.528, None),
    (4.342, 0.4, (1.537, 55.7)),  # 15
    (1.9705, 2.0537, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.3833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-5.93, 1.13e-02, -3.48e-03, 9.41e-04, -6.43e-04, 4.42e-04, -2.43e-04, 9.43e-05, -2.54e-05, 4.84e-06),
    2: (-20.5, 2.08e-02, -2.26e-02, 1.35e-02, -6.79e-03, 2.8e-03, -9.01e-04, 2.25e-04, -4.41e-05, 6.79e-06),
    3: (-4.79, -2.07e-03, 1.71e-04, -2.83e-03, 4.3e-03, -3.37e-03, 1.78e-03, -6.51e-04, 1.67e-04, -2.99e-05),
    4: (-61.9, -1.31e-03, -4.59e-03, 3.65e-03, -8.32e-04, -1.25e-03, 1.72e-03, -1.15e-03, 4.87e-04, -1.41e-04),
    5: (28.7, -1.19e-03, -3.92e-03, 4.64e-03, -2.55e-03, 2.57e-04, 8.49e-04, -7.99e-04, 3.94e-04, -1.25e-04),
    6: (5.88, -3.21e-03, -1.74e-03, 6.26e-03, -1.19e-02, 1.59e-02, -1.51e-02, 1.04e-02, -5.17e-03, 1.86e-03),
    7: (-11.7, -4.78e-03, 5.05e-03, -1.54e-02, 3.03e-02, -3.92e-02, 3.5e-02, -2.22e-02, 1.01e-02, -3.32e-03),
    8: (24.7, -5.53e-03, 1.79e-03, -3.41e-03, 5.02e-03, -5.33e-03, 4.54e-03, -3.14e-03, 1.7e-03, -6.94e-04),
    9: (-1.33, -1.66e-02, 2.09e-03, -2.08e-03, 4.07e-04, 1.91e-03, -3.54e-03, 3.39e-03, -2.07e-03, 8.53e-04),
    10: (96.5, -1.87e-02, -5.39e-04, 1.1e-02, -2.09e-02, 2.31e-02, -1.74e-02, 9.3e-03, -3.58e-03, 9.91e-04),
    11: (-96.2, -2.98e-02, 1.14e-02, -9.63e-03, 1.31e-02, -1.31e-02, 8.55e-03, -3.84e-03, 1.22e-03, -2.77e-04),
    12: (69.5, -4.32e-02, 6.37e-03, 4.01e-04, 1.24e-03, -1.86e-03, 1.11e-03, -3.98e-04, 9.54e-05, -1.58e-05),
    13: (-7.96, 6.31e-03, -1.42e-02, 5.96e-03, -1.69e-03, 3.68e-04, -6.67e-05, 9.32e-06, -8.77e-07, 4.54e-08),
    14: (-95.1, 2.69e-02, -1.04e-02, -4.97e-04, 1.61e-03, -6.46e-04, 1.46e-04, -2.19e-05, 2.3e-06, -1.71e-07),
    15: (-37.8, -7.4e-02, 2.67e-02, -8.15e-03, 2e-03, -3.47e-04, 4.19e-05, -3.55e-06, 2.15e-07, -9.34e-09),
    16: (-7.83, -5.07e-02, 1.75e-02, -4.75e-03, 9.93e-04, -1.56e-04, 1.8e-05, -1.53e-06, 9.48e-08, -4.27e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12504607B2/table-11")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 16, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[15:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
