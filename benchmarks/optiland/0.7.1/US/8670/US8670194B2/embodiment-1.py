"""US8670194B2/embodiment-1: camera lens, 7 elements, 14.546 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14.546 / 2.52
HALF_FIELD = 37.8597

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.1369, 0.7, (1.58332, 59.1)),  # 1
    (9.1393, 1.5825, None),
    (14.9173, 1.73, (1.91082, 35.2)),
    (408.0238, 1.863, None),
    (INF, 3.2838, None),  # 5: stop
    (INF, 1.6496, None),
    (-5.7312, 0.5, (1.84666, 23.8)),
    (-35.0, 0.01, (1.56732, 42.8)),
    (-35.0, 2.83, (1.883, 40.8)),
    (-8.3519, 0.2, None),  # 10
    (25.0833, 4.58, (1.5825, 59.4)),
    (-10.86, 1.45, None),
    (-611.6969, 0.8, (1.684, 31.3)),
    (44.6801, 16.139818, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.85e-05, 1.82e-06, -9.53e-08, 1.88e-09, -1.12e-11),
    2: (0.0, -1.3e-04, -6.84e-07, -3.09e-08, -2.92e-09, 9.26e-11),
    11: (0.0, -1.88e-05, -7.59e-07, 2.03e-08, -1.45e-10, 0.0),
    12: (0.0, 2.69e-04, -4.5e-06, 1.05e-07, -1.05e-09, 4.67e-12),
    14: (0.0, -9.05e-05, 4.19e-06, -8.41e-08, 9.16e-10, -4.09e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-1")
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
