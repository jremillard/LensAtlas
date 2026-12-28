"""US9841586B2/example-2: camera lens, 7 elements, 24.217 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 24.217 / 1.76
HALF_FIELD = 24.3618

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.0272, 4.878, (1.90366, 31.3)),  # 1
    (94.7972, 3.1749, None),
    (55.6591, 1.2, (1.497, 81.6)),
    (8.9143, 8.548, None),
    (INF, 5.7668, None),  # 5: stop
    (-14.4347, 1.0, (1.75211, 25)),
    (41.973, 4.8252, (1.7725, 49.6)),
    (-16.8933, 0.15, None),
    (22.0096, 9.0332, (1.52996, 55.8)),
    (-15.8113, 1.9, None),  # 10
    (-86.9592, 1.4, (1.6355, 23.9)),
    (17.632, 6.3016, None),
    (25.9364, 5.1822, (1.94595, 18)),
    (220.0889, 11.43, None),
    (INF, 4.2, (1.5168, 64.2)),  # 15
    (INF, 1.01429, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -2.86768e-05, -5.27238e-08, 5.67553e-11, -2.80993e-12, 0.0),
    10: (0.0, 6.69403e-05, -5.91281e-08, 0.0, 0.0, 0.0),
    11: (0.00000000000000228019, 5.73625e-06, 6.21066e-07, -7.51177e-09, 2.85176e-11, 2.28019e-15),
    12: (0.726541, -2.96497e-05, 6.16921e-07, -7.30393e-09, 1.96498e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9841586B2/example-2")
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
