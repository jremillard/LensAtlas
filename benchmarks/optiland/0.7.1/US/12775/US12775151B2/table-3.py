"""US12775151B2/table-3: miniature camera lens, 8 elements, 6.574 mm, f/1.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 6.574 / 1.57
HALF_FIELD = 42.356

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.739, 1.191, (1.546, 55.99)),  # 1
    (14.367, 0.05, None),
    (9.1, 0.21, (1.679, 19.238)),
    (4.651, 0.436, None),  # 4: stop
    (15.731, 0.341, (1.546, 55.99)),  # 5
    (31.081, 0.291, None),
    (-325.319, 0.457, (1.679, 19.238)),
    (23.609, 0.1, None),
    (33.554, 0.409, (1.546, 55.99)),
    (-850.402, 0.554, None),  # 10
    (26.446, 0.472, (1.571, 37.403)),
    (24.603, 0.262, None),
    (3.144, 0.549, (1.546, 55.99)),
    (15.584, 1.006, None),
    (29.575, 0.43, (1.537, 55.735)),  # 15
    (2.491, 0.242, None),
    (INF, 0.21, (1.519, 64.197)),
    (INF, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-0.388, 2.28e-03, 4.03e-03, -1.23e-02, 2.58e-02, -3.53e-02, 3.28e-02, -2.15e-02, 1.01e-02, -3.42e-03, 8.23e-04, -1.38e-04, 1.53e-05, -1e-06, 2.96e-08),
    2: (20.5, 5.66e-03, -2.17e-02, 5.44e-02, -9.39e-02, 1.12e-01, -9.2e-02, 5.27e-02, -2.08e-02, 5.5e-03, -8.74e-04, 5.33e-05, 6.94e-06, -1.51e-06, 8.36e-08),
    3: (-7.5, 2.36e-03, -2.35e-02, 6.87e-02, -1.31e-01, 1.77e-01, -1.68e-01, 1.14e-01, -5.59e-02, 1.97e-02, -4.93e-03, 8.48e-04, -9.49e-05, 6.14e-06, -1.71e-07),
    4: (-2.98, 2.95e-03, -1.97e-02, 7.38e-02, -1.64e-01, 2.41e-01, -2.33e-01, 1.46e-01, -5.23e-02, 4.18e-03, 5.69e-03, -3.06e-03, 7.52e-04, -9.57e-05, 5.08e-06),
    5: (-1.06, -9.73e-03, -4.18e-03, 1.31e-02, -6.54e-02, 1.95e-01, -3.68e-01, 4.64e-01, -4.05e-01, 2.48e-01, -1.06e-01, 3.13e-02, -6.02e-03, 6.82e-04, -3.45e-05),
    6: (98.8, -7.95e-03, -3.46e-02, 1.46e-01, -4.4e-01, 8.95e-01, -1.27e+00, 1.3e+00, -9.61e-01, 5.17e-01, -2e-01, 5.44e-02, -9.84e-03, 1.06e-03, -5.19e-05),
    7: (0.0, -1.16e-02, -7.59e-03, 1.1e-02, -7.01e-02, 2.33e-01, -4.7e-01, 6.19e-01, -5.59e-01, 3.52e-01, -1.55e-01, 4.7e-02, -9.29e-03, 1.08e-03, -5.66e-05),
    8: (0.0, -2.98e-03, -4.38e-02, 1.24e-01, -2.4e-01, 3.23e-01, -3.11e-01, 2.19e-01, -1.13e-01, 4.26e-02, -1.17e-02, 2.24e-03, -2.86e-04, 2.19e-05, -7.52e-07),
    9: (99.0, -2.32e-02, -1.76e-02, 2.47e-02, 6.92e-04, -4.83e-02, 7.84e-02, -6.96e-02, 4.01e-02, -1.57e-02, 4.21e-03, -7.67e-04, 9.04e-05, -6.22e-06, 1.9e-07),
    10: (99.0, -2.13e-02, -1.58e-02, 2.88e-02, -4.04e-02, 4.25e-02, -3.32e-02, 1.93e-02, -8.3e-03, 2.62e-03, -5.95e-04, 9.42e-05, -9.81e-06, 6.01e-07, -1.63e-08),
    11: (0.0, 1.87e-03, -3.28e-02, 5.74e-02, -6.58e-02, 5.29e-02, -3.13e-02, 1.37e-02, -4.43e-03, 1.05e-03, -1.77e-04, 2.09e-05, -1.63e-06, 7.5e-08, -1.54e-09),
    12: (-99.0, -1.52e-02, -6.58e-02, 9.99e-02, -8.95e-02, 5.69e-02, -2.68e-02, 9.39e-03, -2.43e-03, 4.6e-04, -6.25e-05, 5.89e-06, -3.65e-07, 1.34e-08, -2.19e-10),
    13: (-11.4, 6.49e-02, -8.03e-02, 6.13e-02, -3.74e-02, 1.72e-02, -5.84e-03, 1.44e-03, -2.59e-04, 3.36e-05, -3.1e-06, 1.98e-07, -8.29e-09, 2.04e-10, -2.25e-12),
    14: (5.22, 5.9e-02, -3.31e-02, 7.45e-03, -6.63e-04, 5.16e-06, -4.52e-05, 2.56e-05, -6.37e-06, 9.37e-07, -8.79e-08, 5.33e-09, -2.01e-10, 4.28e-12, -3.88e-14),
    15: (34.2, -9.39e-02, 3.08e-02, -9.71e-03, 2.68e-03, -5.4e-04, 7.83e-05, -8.3e-06, 6.54e-07, -3.83e-08, 1.66e-09, -5.12e-11, 1.07e-12, -1.36e-14, 7.94e-17),
    16: (-6.51, -6.37e-02, 2.49e-02, -8.23e-03, 2.09e-03, -3.9e-04, 5.34e-05, -5.36e-06, 3.96e-07, -2.14e-08, 8.35e-10, -2.3e-11, 4.21e-13, -4.64e-15, 2.32e-17),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775151B2/table-3")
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
