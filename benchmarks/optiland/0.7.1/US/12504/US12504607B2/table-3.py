"""US12504607B2/table-3: miniature camera lens, 8 elements, 9.831 mm, f/1.7999. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.831 / 1.7999
HALF_FIELD = 38.83675

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6764, 0.5582, (1.546, 56)),  # 1: stop
    (4.9266, 0.1825, None),
    (4.5719, 1.1026, (1.546, 56)),
    (29.3737, 0.0322, None),
    (19.2492, 0.28, (1.656, 21.5)),  # 5
    (6.4991, 0.3665, None),
    (9.4151, 0.6246, (1.546, 56)),
    (17.91, 0.8221, None),
    (-20.506, 0.6336, (1.677, 19.2)),
    (280.767, 0.3832, None),  # 10
    (128.127, 0.5286, (1.64, 24)),
    (346.168, 0.7149, None),
    (7.9891, 0.9419, (1.57, 37.4)),
    (-8.8338, 0.3268, None),
    (4.9277, 0.4106, (1.537, 55.7)),  # 15
    (1.8499, 2.2768, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.3734, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.55, 6.06e-03, -4.02e-04, -7.37e-04, 6.67e-04, -3.58e-04, 1.18e-04, -2.27e-05, 1.65e-06, 3.38e-07),
    2: (-10.1, 3.43e-03, -1.6e-03, -7.51e-04, 1.56e-03, -1.24e-03, 6.3e-04, -2.18e-04, 5.26e-05, -8.98e-06),
    3: (-4.01, 7.27e-05, 4.29e-04, -1.78e-03, 2.81e-03, -2.47e-03, 1.47e-03, -6.07e-04, 1.79e-04, -3.81e-05),
    4: (-96.0, -3.7e-03, -2.07e-03, -9.95e-04, 4.24e-03, -4.26e-03, 2.56e-03, -1.06e-03, 3.12e-04, -6.69e-05),
    5: (20.1, -3.29e-03, -9.39e-04, -4.1e-04, 2.32e-03, -1.91e-03, 7.35e-04, -9.15e-05, -4.58e-05, 2.74e-05),
    6: (5.98, -5.7e-03, -1e-03, 5.49e-03, -1.09e-02, 1.35e-02, -1.13e-02, 6.56e-03, -2.7e-03, 7.92e-04),
    7: (-17.8, -4.03e-03, 1.18e-03, -3.24e-03, 5.91e-03, -6.91e-03, 5.63e-03, -3.25e-03, 1.35e-03, -4.02e-04),
    8: (20.2, -4.23e-03, -2.8e-03, 8.57e-03, -1.64e-02, 2.12e-02, -1.9e-02, 1.21e-02, -5.53e-03, 1.82e-03),
    9: (-15.9, -1.23e-02, 1.2e-03, -4.58e-03, 6.21e-03, -5.1e-03, 2.18e-03, -2.77e-05, -5.37e-04, 3.36e-04),
    10: (-96.0, -1.22e-02, -2.46e-03, 7.41e-03, -9.66e-03, 7.93e-03, -4.7e-03, 2.08e-03, -6.87e-04, 1.69e-04),
    11: (96.0, -2.58e-02, 3.08e-03, 3.09e-03, -1.5e-03, -9.22e-04, 1.31e-03, -7.25e-04, 2.47e-04, -5.65e-05),
    12: (49.4, -3.16e-02, 1.11e-03, 4.06e-03, -1.93e-03, 2.97e-05, 3.85e-04, -2.19e-04, 6.79e-05, -1.36e-05),
    13: (-8.67, 5.79e-03, -1.13e-02, 4.98e-03, -1.81e-03, 5.58e-04, -1.44e-04, 3.01e-05, -4.92e-06, 6.19e-07),
    14: (-78.2, 1.72e-02, -4.85e-03, -1.49e-03, 1.42e-03, -5.24e-04, 1.23e-04, -2.02e-05, 2.39e-06, -2.06e-07),
    15: (-71.9, -7.17e-02, 2.59e-02, -7.78e-03, 1.84e-03, -3.15e-04, 3.81e-05, -3.3e-06, 2.07e-07, -9.44e-09),
    16: (-8.25, -4.68e-02, 1.63e-02, -4.44e-03, 9.27e-04, -1.46e-04, 1.72e-05, -1.51e-06, 9.9e-08, -4.79e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12504607B2/table-3")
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
