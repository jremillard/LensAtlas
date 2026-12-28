"""US12386162B2/example-20: camera lens, 13 elements, 36.41 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 36.41 / 1.45
HALF_FIELD = 30.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (117.5254, 2.0, (1.71736, 29.6)),  # 1
    (26.9952, 8.652, None),
    (42.97983, 2.5, (1.48749, 70.3)),
    (34.72137, 5.0, (1.94595, 18)),
    (45.1749, 9.389, None),  # 5
    (-52.71945, 6.0, (1.603, 65.4)),
    (-131.66451, 0.2, None),
    (55.12835, 9.0, (1.7725, 49.6)),
    (-66.63993, 0.2, None),
    (57.67591, 13.0, (1.59319, 67.9)),  # 10
    (-28.99052, 1.5, (1.6727, 32.2)),
    (230.60272, 5.399, None),
    (INF, 13.354, None),  # 13: stop
    (-30.96994, 1.0, (1.6727, 32.2)),
    (1151.9058, 2.0, None),  # 15
    (-406.76312, 4.0, (1.77377, 47.2)),
    (-45.06075, 0.881, None),
    (140.10078, 6.0, (1.59319, 67.9)),
    (-58.07296, 0.5, None),
    (-100.0, 7.0, (1.59319, 67.9)),  # 20
    (-30.10496, 0.5, None),
    (74.17179, 3.0, (1.94595, 18)),
    (67.04188, 7.824, None),
    (-26.97932, 1.5, (1.64769, 33.7)),
    (-290.34268, 7.0, None),  # 25
    (INF, 1.6, (1.5168, 63.9)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -6.93107e-07, -4.54051e-10, 1.72053e-12, -1.39325e-15),
    16: (0.0, -1.46752e-05, -1.19814e-08, 3.20679e-11, -2.43972e-13),
    24: (0.0, 1.09875e-05, 2.56103e-09, -8.6467e-12, -3.14024e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-20")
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
# From surface 25, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[24:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
