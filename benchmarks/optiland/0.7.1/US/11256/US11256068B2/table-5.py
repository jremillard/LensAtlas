"""US11256068B2/table-5: miniature camera lens, 7 elements, 5.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.5 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.31, 0.872, (1.544, 56.1)),  # 1: stop
    (9.7, 0.188, None),
    (6.75, 0.23, (1.671, 19.3)),
    (3.8, 0.489, None),
    (16.19, 0.385, (1.544, 56.1)),  # 5
    (167.06, 0.3, None),
    (-23.8, 0.305, (1.661, 20.4)),
    (40.38, 0.366, None),
    (5.35, 0.37, (1.568, 37.4)),
    (5.32, 0.395, None),  # 10
    (3.24, 0.686, (1.544, 56.1)),
    (-6.56, 0.717, None),
    (-3.58, 0.4, (1.544, 56.1)),
    (3.42, 0.305, None),
    (INF, 0.21, (1.514, 64.1)),  # 15
    (INF, 0.482, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.1399, 1.26e-02, -2.6e-03, 8e-03, -1e-02, 7.3e-03, -3.1e-03, 7e-04, -1e-04, 0.0),
    2: (17.5707, -2.66e-02, 1.36e-02, -1.3e-03, -5.1e-03, 3.9e-03, -1.4e-03, 2e-04, -1.65e-05, 0.0),
    3: (13.9756, -6.93e-02, 4.68e-02, 5.3e-03, -3.62e-02, 3.29e-02, -1.52e-02, 3.7e-03, -4e-04, 0.0),
    4: (0.8385, -4.79e-02, 2.99e-02, 4.94e-02, -1.079e-01, 1.034e-01, -5.42e-02, 1.49e-02, -1.6e-03, 0.0),
    5: (0.0, -4.61e-02, 5.4e-02, -1.587e-01, 2.603e-01, -2.573e-01, 1.493e-01, -4.69e-02, 6.2e-03, 0.0),
    6: (-7.534, -4.48e-02, 2.74e-02, -7.81e-02, 1.061e-01, -8.65e-02, 4.12e-02, -1.04e-02, 1.1e-03, 0.0),
    7: (0.0, -7.64e-02, 7.78e-02, -1.673e-01, 1.988e-01, -1.446e-01, 6.32e-02, -1.51e-02, 1.5e-03, 0.0),
    8: (0.0, -8.47e-02, 9.2e-02, -1.359e-01, 1.217e-01, -6.8e-02, 2.32e-02, -4.4e-03, 4e-04, 0.0),
    9: (0.0, -1.262e-01, 1.233e-01, -9.66e-02, 5.01e-02, -1.76e-02, 4e-03, -5e-04, 3.07e-05, 0.0),
    10: (-54.7889, -1.208e-01, 8.16e-02, -4.62e-02, 1.81e-02, -4.9e-03, 9e-04, -1e-04, 4.45e-06, 0.0),
    11: (-8.7794, -1.28e-02, -2.2e-03, 1e-03, -1e-03, 4e-04, -1e-04, 4.45e-06, -1.33e-07, 0.0),
    12: (-40.2521, 2.95e-02, -1.89e-02, 4.9e-03, -9e-04, 2e-04, -1.76e-05, 1.16e-06, -3.12e-08, 0.0),
    13: (-3.6141, -5.5e-02, 8.7e-03, 1.9e-03, -7e-04, 1e-04, -6.62e-06, 2.36e-07, -3.47e-09, 0.0),
    14: (-15.7838, -3.78e-02, 9.6e-03, -1.3e-03, 1e-04, -1.72e-06, -1.76e-07, 1.4e-08, -4.05e-10, 4.26e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256068B2/table-5")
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
