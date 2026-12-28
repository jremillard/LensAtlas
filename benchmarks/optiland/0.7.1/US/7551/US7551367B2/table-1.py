"""US7551367B2/table-1: camera lens, 10 elements, 24.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.241, 2.8, (1.772499, 49.6)),  # 1
    (29.0, 6.93, None),
    (89.022, 2.3, (1.754998, 52.32)),
    (32.0, 7.5, None),
    (67.193, 5.56, (1.901355, 31.55)),  # 5
    (-183.632, 4.34, None),
    (INF, 0.72, None),
    (50.462, 1.7, (1.729157, 54.68)),
    (31.529, 8.36, None),
    (INF, -1.0, None),  # 10
    (29.731, 7.37, (1.804, 46.57)),
    (-91.413, 0.2, None),
    (-4167.443, 1.89, (1.717362, 29.52)),
    (40.421, 9.42, None),
    (INF, 8.18, None),  # 15: stop
    (-16.352, 1.5, (1.805181, 25.46)),
    (-1456.241, 3.01, (1.816, 46.62)),
    (-40.911, 0.15, None),
    (-250.388, 6.5, (1.618, 63.33)),
    (-24.683, 0.15, None),  # 20
    (-133.591, 5.5, (1.772499, 49.6)),
    (-30.008, 38.493863, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.0744, -2.026e-06, -2.592e-09, 1.22e-12, -4.405e-15, 0.0),
    18: (-0.086, 1.969e-05, 9.863e-09, 2.937e-11, -3.136e-13, 4.395e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7551367B2/table-1")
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
