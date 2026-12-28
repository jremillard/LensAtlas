"""US10379325B2/example-4: camera lens, 12 elements, 83.3 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 83.3 / 1.24
HALF_FIELD = 14.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (97.201, 4.81, (1.90043, 37.37)),  # 1
    (148.986, 1.0, None),
    (66.353, 11.54, (1.43875, 94.93)),
    (-632.509, 0.14, None),
    (-1414.424, 2.4, (1.62606, 39.09)),  # 5
    (69.003, 11.05, None),
    (59.918, 5.91, (1.90043, 37.37)),
    (147.457, 0.15, None),
    (37.666, 10.38, (1.59522, 67.74)),
    (164.39, 1.8, None),  # 10
    (176.546, 2.37, (1.6546, 37.95)),
    (22.719, 10.92, None),
    (INF, 6.68, None),  # 13: stop
    (-36.132, 1.36, (1.6869, 35)),
    (42.732, 12.48, (1.883, 40.76)),  # 15
    (-37.34, 0.98, None),
    (-32.889, 1.35, (1.72439, 32.05)),
    (76.992, 8.48, (1.76385, 48.51)),
    (-71.354, 0.15, None),
    (1571.279, 5.37, (1.88202, 37.22)),  # 20
    (-75.713, 1.53, None),
    (24017.317, 2.21, (1.95375, 32.32)),
    (-437.17, 37.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -2.29028e-06, -8.76024e-09, 1.93054e-11, -3.50986e-14),
    21: (1.7382, -9.97607e-07, -9.31403e-09, 2.03945e-11, -3.31404e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379325B2/example-4")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
