"""US8717686B2/example-1: camera lens, 12 elements, 28.7 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 28.7 / 1.85
HALF_FIELD = 37.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.1524, 1.5, (1.7725, 49.61)),  # 1
    (22.6487, 6.3, None),
    (64.7809, 3.5, (1.83481, 42.73)),
    (150.0, 1.7, (1.5168, 63.88)),
    (32.5, 0.1, (1.55389, 38.23)),  # 5
    (28.4668, 15.0, None),
    (41.4076, 4.5, (1.83481, 42.73)),
    (-157.2545, 1.4, (1.51742, 52.32)),
    (39.7009, 11.23, None),
    (31.9258, 5.8146, (1.6968, 55.52)),  # 10
    (-152.5356, 3.9, None),
    (INF, 0.9989, None),  # 12: stop
    (89.3478, 1.3, (1.51742, 52.2)),
    (39.6652, 5.0, None),
    (-26.3069, 1.4, (1.78472, 25.64)),  # 15
    (50.5684, 3.5, (1.59319, 67.87)),
    (-98.4501, 0.5, None),
    (151.4501, 3.0, (1.7725, 49.62)),
    (-89.8749, 1.1, None),
    (-169.6497, 4.5, (1.804, 46.6)),  # 20
    (-29.454, 38.899672, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.67675e-06, -7.54681e-09, -1.54602e-11, -1.8389e-14),
    19: (0.0, 1.47607e-05, -2.02245e-10, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8717686B2/example-1")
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
