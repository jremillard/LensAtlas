"""US12504607B2/table-9: miniature camera lens, 8 elements, 9.283 mm, f/1.813. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.283 / 1.813
HALF_FIELD = 40.61125

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.5434, 0.5697, (1.546, 56)),  # 1: stop
    (4.1345, 0.1409, None),
    (3.8673, 1.1644, (1.537, 55.7)),
    (24.4374, 0.0444, None),
    (15.9498, 0.28, (1.667, 20.4)),  # 5
    (6.0455, 0.3002, None),
    (9.1066, 0.4534, (1.537, 55.7)),
    (15.6582, 0.8365, None),
    (-24.7402, 0.5042, (1.667, 20.4)),
    (37.8311, 0.3987, None),  # 10
    (28.1962, 0.5749, (1.644, 23.5)),
    (35.1395, 0.6018, None),
    (4.7571, 0.8255, (1.57, 37.4)),
    (-225.201, 0.512, None),
    (4.1019, 0.4098, (1.537, 55.7)),  # 15
    (1.8993, 2.0819, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.3833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-5.89, 1.13e-02, -3.45e-03, 8.21e-04, -4.78e-04, 3.15e-04, -1.76e-04, 6.98e-05, -1.91e-05, 3.69e-06),
    2: (-20.8, 1.93e-02, -2.03e-02, 1.2e-02, -6.07e-03, 2.57e-03, -8.73e-04, 2.39e-04, -5.24e-05, 9.05e-06),
    3: (-4.66, -1.61e-03, -1.11e-03, 5.05e-04, -5.26e-04, 1.23e-03, -1.28e-03, 7.99e-04, -3.28e-04, 9.17e-05),
    4: (-71.7, 1.11e-03, -1.02e-02, 1.23e-02, -1.05e-02, 6.57e-03, -2.77e-03, 6.98e-04, -5.52e-05, -2.77e-05),
    5: (28.2, 1.97e-03, -9.62e-03, 1.3e-02, -1.21e-02, 7.89e-03, -3.38e-03, 7.98e-04, -4.03e-06, -6.75e-05),
    6: (5.84, -2.71e-03, -2.12e-03, 4.67e-03, -5.81e-03, 4.4e-03, -1.85e-03, 1.42e-04, 3.19e-04, -2.11e-04),
    7: (-14.2, -4.83e-03, 2.89e-03, -8.01e-03, 1.62e-02, -2.15e-02, 1.96e-02, -1.26e-02, 5.84e-03, -1.95e-03),
    8: (23.9, -5.16e-03, -2.36e-03, 1.05e-02, -2.36e-02, 3.45e-02, -3.45e-02, 2.42e-02, -1.21e-02, 4.34e-03),
    9: (38.6, -1.64e-02, 3.95e-03, -1.55e-02, 3.58e-02, -5.33e-02, 5.32e-02, -3.7e-02, 1.83e-02, -6.5e-03),
    10: (-4.44, -1.8e-02, -3.49e-03, 1.52e-02, -2.37e-02, 2.35e-02, -1.64e-02, 8.27e-03, -3.04e-03, 8.09e-04),
    11: (95.7, -3.06e-02, 7.77e-03, -3.61e-03, 7.16e-03, -8.64e-03, 6.07e-03, -2.8e-03, 8.92e-04, -2.01e-04),
    12: (80.6, -4.14e-02, 4.82e-03, 1.21e-03, 9.34e-04, -1.84e-03, 1.17e-03, -4.37e-04, 1.08e-04, -1.83e-05),
    13: (-7.12, 6.82e-03, -1.28e-02, 5.68e-03, -2e-03, 5.96e-04, -1.43e-04, 2.53e-05, -3.18e-06, 2.78e-07),
    14: (94.6, 2.33e-02, -5.88e-03, -2.27e-03, 1.95e-03, -6.59e-04, 1.37e-04, -1.93e-05, 1.91e-06, -1.36e-07),
    15: (-36.5, -7.66e-02, 2.85e-02, -8.66e-03, 2.07e-03, -3.5e-04, 4.11e-05, -3.37e-06, 1.96e-07, -8.14e-09),
    16: (-7.65, -5.04e-02, 1.77e-02, -4.83e-03, 1.01e-03, -1.56e-04, 1.77e-05, -1.48e-06, 9.02e-08, -4e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12504607B2/table-9")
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
