"""US12535653B2/table-15: camera lens, 6 elements, 6.541 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.541 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.0106, 1.2, (1.52, 64.21)),  # 1
    (4.6823, 4.164, None),
    (-6.212, 5.2857, (1.88, 39.23)),
    (-7.3464, 1.0524, None),
    (INF, -0.8, None),  # 5: stop
    (8.0464, 3.5659, (1.62, 63.44)),
    (-33.7204, 0.6226, None),
    (17.4473, 2.5, (1.85, 23.79)),
    (4.1592, 4.5244, (1.5, 81.59)),
    (-75.0, 1.1151, None),  # 10
    (98.0, 1.9857, (1.68, 31.09)),
    (-86.0, 0.4, None),
    (INF, 0.55, (1.52, 64.21)),
    (INF, 1.7086, None),
    (INF, 0.5, (1.52, 64.21)),  # 15
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.7485, 3.0707e-04, 1.9789e-05, 3.6955e-07, 7.2954e-08, 1.7549e-09, -2.3718e-10, 1.0165e-11),
    4: (-0.3659, 8.4171e-05, 2.1687e-05, -2.007e-06, 1.3099e-07, -4.7212e-09, 9.4125e-11, -8.1406e-13),
    6: (-0.3621, -2.7111e-04, 4.9174e-05, -7.676e-06, 8.1391e-07, -5.2065e-08, 1.8475e-09, -2.7109e-11),
    7: (13.1555, -7.7e-04, 3.5107e-05, -1.6375e-06, 1.7813e-07, -1.3856e-08, 6.3232e-10, -1.1174e-11),
    11: (52.2501, -3.1051e-03, -4.1085e-05, -1.465e-06, -4.5232e-07, 7.6e-08, -4.8543e-09, 9.7846e-11),
    12: (14.238, -2.1774e-03, -2.3236e-04, 4.4864e-05, -5.0794e-06, 3.2486e-07, -1.0883e-08, 1.4665e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12535653B2/table-15")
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
# From surface 12, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
