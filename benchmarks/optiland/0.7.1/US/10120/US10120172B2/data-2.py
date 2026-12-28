"""US10120172B2/data-2: camera lens, 9 elements, 39 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 39 / 3.6
HALF_FIELD = 19.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.682, 2.75, (1.85478, 24.8)),  # 1
    (117.687, 0.8, (1.497, 81.5)),
    (8.41, 6.29, None),
    (-72.828, 1.85, (1.7725, 49.6)),
    (-29.29, 4.13, None),  # 5
    (-13.251, 0.8, (1.78472, 25.7)),
    (202.287, 4.04, (1.59522, 67.7)),
    (-14.603, 0.15, None),
    (43.892, 4.62, (1.58313, 59.4)),
    (-15.067, 0.5, None),  # 10
    (INF, 2.03, None),  # 11: stop
    (-558.242, 1.31, (1.95906, 17.5)),
    (-47.028, 0.55, (1.801, 35)),
    (19.493, 10.16, None),
    (INF, 15.17, None),  # 15
    (674.652, 4.9, (1.62299, 58.2)),
    (-32.728, 34.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.74861e-05, -8.78159e-08, 0.0, 0.0),
    10: (0.0, 2.05951e-05, -8.41224e-08, 6.16965e-10, -3.37403e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10120172B2/data-2")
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
