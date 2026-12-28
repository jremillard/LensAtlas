"""US9122040B2/table-7: wide-angle lens, 11 elements, 4.4 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 4.4 / 1.4
HALF_FIELD = 50.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.063, 2.507, (1.6935, 53.2)),  # 1
    (13.747, 5.014, None),
    (18.645, 1.8, (1.7725, 49.6)),
    (11.252, 4.203, None),
    (-202.176, 1.4, (1.618, 63.4)),  # 5
    (9.922, 9.396, None),
    (22.295, 3.227, (1.90366, 31.3)),
    (-46.657, 1.659, None),
    (-15.83, 1.2, (1.84666, 23.8)),
    (-24.909, 0.111, None),  # 10
    (26.158, 3.2, (1.48749, 70.4)),
    (-20.155, 2.0, None),
    (INF, 4.191, None),  # 13: stop
    (-9.64, 0.8, (1.6727, 32.2)),
    (8.529, 3.642, (1.497, 81.6)),  # 15
    (-12.227, 0.1, None),
    (13.218, 3.808, (1.85135, 40.1)),
    (-21.329, 0.8, None),
    (26.725, 0.8, (1.90366, 31.3)),
    (7.0, 3.651, (1.48749, 70.4)),  # 20
    (-45.945, 4.0, None),
    (INF, 1.1, (1.51633, 64.1)),
    (INF, 2.006653, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.835e-05, -2.794e-07, 4.034e-10),
    2: (0.0, 8.188e-05, 2.279e-07, -4.562e-09),
    17: (0.0, -1.464e-04, -4.667e-07, 0.0),
    18: (0.0, 3.429e-06, -9.581e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122040B2/table-7")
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
