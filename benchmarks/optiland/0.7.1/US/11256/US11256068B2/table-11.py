"""US11256068B2/table-11: miniature camera lens, 7 elements, 6.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.77 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 41.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.67, 1.031, (1.544, 56.1)),  # 1: stop
    (9.43, 0.2, None),
    (6.95, 0.23, (1.68, 18.4)),
    (4.29, 0.622, None),
    (59.38986, 0.437, (1.544, 56.1)),  # 5
    (-50.84, 0.264, None),
    (-23.5, 0.326, (1.68, 18.4)),
    (-61.66, 0.571, None),
    (6.42, 0.359, (1.568, 37.4)),
    (6.69, 0.493, None),  # 10
    (3.06, 0.552, (1.544, 56.1)),
    (9.8, 1.43, None),
    (-3.48, 0.403, (1.544, 56.1)),
    (10.26, 0.181, None),
    (INF, 0.21, (1.514, 64.2)),  # 15
    (INF, 0.521, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0111, 3.1e-03, 1.15e-02, -1.76e-02, 1.7e-02, -1.02e-02, 3.8e-03, -9e-04, 1e-04, -6.32e-06),
    2: (14.6338, -1.81e-02, 8.7e-03, -5.3e-03, 3.9e-03, -2.4e-03, 1e-03, -2e-04, 3.43e-05, -2.02e-06),
    3: (13.0489, -4.53e-02, 3.01e-02, -1.65e-02, 1.39e-02, -1.11e-02, 5.9e-03, -1.9e-03, 3e-04, -2.53e-05),
    4: (2.07, -3.02e-02, 1.9e-02, 9.5e-03, -2.39e-02, 2.34e-02, -1.37e-02, 4.8e-03, -1e-03, 1e-04),
    5: (0.0, -1.58e-02, -3.02e-02, 7.16e-02, -1.026e-01, 9.14e-02, -5.12e-02, 1.76e-02, -3.4e-03, 3e-04),
    6: (94.2471, -2.14e-02, -1.01e-02, 9.3e-03, -7.2e-03, 5.4e-03, -3.1e-03, 1.1e-03, -2e-04, 1.63e-05),
    7: (0.0, -1.67e-02, -4.37e-02, 7.2e-02, -7.91e-02, 5.68e-02, -2.59e-02, 7.2e-03, -1.1e-03, 1e-04),
    8: (0.0, -1.86e-02, -2.36e-02, 3.34e-02, -3.05e-02, 1.82e-02, -6.9e-03, 1.6e-03, -2e-04, 1.17e-05),
    9: (0.0, -3.96e-02, 2.03e-02, -1.08e-02, 4.1e-03, -1.1e-03, 2e-04, -2.52e-05, 1.79e-06, -5.46e-08),
    10: (-55.6301, -4.79e-02, 2.1e-02, -8.2e-03, 2.4e-03, -5e-04, 1e-04, -7.14e-06, 3.78e-07, -8.43e-09),
    11: (-7.3401, 2.3e-03, -4.6e-03, 4e-04, 1.39e-06, -2.88e-06, 3.4e-07, -2.51e-08, 1.01e-09, -1.63e-11),
    12: (-70.2827, 2.58e-02, -1.1e-02, 1.9e-03, -2e-04, 1.02e-05, -2.06e-07, -1.08e-08, 7.73e-10, -1.41e-11),
    13: (-5.4006, -3.24e-02, 6.5e-03, -6e-04, 1e-04, -6.11e-06, 4.47e-07, -1.95e-08, 4.53e-10, -4.35e-12),
    14: (-81.9062, -1.74e-02, 2.5e-03, -2e-04, 1.41e-05, -1.05e-06, 7.83e-08, -3.6e-09, 8.34e-11, -7.6e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256068B2/table-11")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
