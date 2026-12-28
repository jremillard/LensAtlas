"""US8861085B2/example-2: camera lens, 8 elements, 28.49 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.49 / 2.86
HALF_FIELD = 37.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.313, 3.6, (1.51633, 64.1)),  # 1
    (285.101, 0.1, None),
    (38.374, 1.5, (1.6516, 58.5)),
    (19.3, 6.42, None),
    (261.911, 1.5, (1.58913, 61.1)),  # 5
    (23.197, 10.93, None),
    (26.693, 3.58, (1.83481, 42.7)),
    (-1395.633, 7.14, None),
    (9611.001, 1.79, (1.72916, 54.7)),
    (-124.326, 1.19, None),  # 10
    (INF, 4.0, None),  # 11: stop
    (-16.832, 3.0, (1.80518, 25.4)),
    (600.919, 1.11, None),
    (172.114, 3.72, (1.755, 52.3)),
    (-21.371, 0.68, None),  # 15
    (-156.061, 2.75, (1.58313, 59.4)),
    (-30.556, 39.66, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.13949e-05, -1.04037e-08, -9.66743e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861085B2/example-2")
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
