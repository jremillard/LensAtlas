"""US11971607B2/example-1: camera lens, 17 elements, 34 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 34 / 1.24
HALF_FIELD = 32.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (125.457, 3.0, (1.58313, 59.4)),  # 1
    (26.747, 19.23, None),
    (-46.592, 1.9, (1.66565, 35.6)),
    (110.744, 8.76, (2.0509, 26.9)),
    (-64.565, 3.12, None),  # 5
    (-41.338, 2.0, (1.85478, 24.8)),
    (-82.81, 0.2, None),
    (144.476, 12.92, (1.76385, 48.5)),
    (-40.675, 2.0, (1.85478, 24.8)),
    (-64.396, 8.73, None),  # 10
    (58.201, 5.82, (1.95375, 32.3)),
    (685.542, 0.15, None),
    (39.004, 9.23, (1.43875, 94.7)),
    (-124.064, 1.7, (1.738, 32.3)),
    (27.192, 7.61, None),  # 15
    (INF, 7.49, None),  # 16: stop
    (-34.76, 5.52, (1.43875, 94.7)),
    (-19.548, 1.4, (1.72047, 34.7)),
    (-114.254, 0.2, None),
    (77.625, 8.92, (1.43875, 94.7)),  # 20
    (-34.513, 0.2, None),
    (170.198, 6.4, (1.85135, 40.1)),
    (-58.632, 1.2, None),
    (66.386, 4.84, (1.95375, 32.3)),
    (-497.27, 1.7, (1.6134, 44.3)),  # 25
    (31.64, 3.76, None),
    (71.096, 8.3, (1.43875, 94.7)),
    (-45.403, 1.6, (1.72047, 34.7)),
    (2329.439, 17.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.0045e-06, -1.32033e-09, -8.45871e-12, 1.57614e-14, -2.16397e-17),
    22: (0.0, -4.34292e-06, 5.62945e-10, -2.8061e-12, 2.56213e-15, -2.64844e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11971607B2/example-1")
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
