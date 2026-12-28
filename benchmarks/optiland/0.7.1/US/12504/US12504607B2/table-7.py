"""US12504607B2/table-7: miniature camera lens, 8 elements, 9.764 mm, f/1.7718. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.764 / 1.7718
HALF_FIELD = 39.1701

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6568, 0.6617, (1.546, 56)),  # 1: stop
    (4.531, 0.2113, None),
    (4.2039, 1.1261, (1.546, 56)),
    (33.712, 0.0497, None),
    (20.7377, 0.28, (1.667, 20.4)),  # 5
    (6.3854, 0.2927, None),
    (9.1798, 0.6202, (1.57, 37.4)),
    (12.2955, 0.7664, None),
    (-64.6212, 0.6263, (1.667, 20.4)),
    (38.3303, 0.4703, None),  # 10
    (24.8395, 0.548, (1.644, 23.5)),
    (27.302, 0.653, None),
    (5.5793, 0.6689, (1.57, 37.4)),
    (-2161.96, 0.554, None),
    (4.1787, 0.4002, (1.537, 55.7)),  # 15
    (2.0077, 2.1584, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.3833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.1, 7.32e-03, -1.46e-03, 3.39e-04, -2.53e-04, 1.73e-04, -9.08e-05, 3.39e-05, -8.98e-06, 1.69e-06),
    2: (-13.3, 7.95e-03, -5.64e-03, 1.84e-03, -3.04e-04, -1.28e-04, 1.35e-04, -5.99e-05, 1.67e-05, -3.15e-06),
    3: (-4.59, 4.71e-04, -1.08e-03, 4.01e-04, -3.56e-05, 3.82e-05, -4.43e-05, 3.02e-05, -1.3e-05, 3.66e-06),
    4: (-58.4, -2.21e-03, -5.74e-03, 4.27e-03, -5.37e-04, -1.26e-03, 1.19e-03, -6e-04, 2.01e-04, -4.75e-05),
    5: (32.8, 1.11e-03, -5.73e-03, 4.88e-03, -1.58e-03, -3.34e-04, 6.04e-04, -3.21e-04, 1.03e-04, -2.24e-05),
    6: (5.98, -3.14e-03, -2.09e-03, 3.98e-03, -5.25e-03, 4.95e-03, -3.36e-03, 1.64e-03, -5.74e-04, 1.43e-04),
    7: (-14.6, -5e-03, 2.91e-03, -6.65e-03, 1.24e-02, -1.5e-02, 1.26e-02, -7.47e-03, 3.18e-03, -9.71e-04),
    8: (18.5, -5.02e-03, -1.07e-03, 5.88e-03, -1.21e-02, 1.64e-02, -1.51e-02, 9.83e-03, -4.57e-03, 1.52e-03),
    9: (86.0, -1.26e-02, 1.03e-03, -1.07e-03, -4.85e-04, 2.46e-03, -3.46e-03, 2.9e-03, -1.62e-03, 6.21e-04),
    10: (96.4, -1.44e-02, -5.76e-04, 6.66e-03, -1.14e-02, 1.14e-02, -7.87e-03, 3.87e-03, -1.37e-03, 3.52e-04),
    11: (75.0, -2.77e-02, 7.72e-03, -2.89e-03, 2.67e-03, -2.7e-03, 1.78e-03, -7.95e-04, 2.48e-04, -5.5e-05),
    12: (-96.5, -3.56e-02, 8.57e-03, -3.67e-03, 3.18e-03, -2.18e-03, 1.01e-03, -3.2e-04, 7.19e-05, -1.14e-05),
    13: (-5.23, 2.44e-03, -4.27e-03, 2.55e-04, -5.4e-06, 1.01e-04, -5.63e-05, 1.47e-05, -2.31e-06, 2.35e-07),
    14: (-35.8, 1.4e-02, 4.57e-03, -7.42e-03, 3.45e-03, -9.6e-04, 1.81e-04, -2.44e-05, 2.4e-06, -1.71e-07),
    15: (-36.6, -7.85e-02, 3.39e-02, -1.17e-02, 2.93e-03, -4.95e-04, 5.56e-05, -4.02e-06, 1.66e-07, -1.29e-09),
    16: (-8.1, -5.05e-02, 1.98e-02, -6.3e-03, 1.5e-03, -2.63e-04, 3.37e-05, -3.17e-06, 2.2e-07, -1.13e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12504607B2/table-7")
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
