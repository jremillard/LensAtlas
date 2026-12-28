"""US12554178B2/example-5: camera lens, 20 elements, 89.85 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 89.85 / 3.5
HALF_FIELD = 13.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (-45.764, 4.45, (1.90061, 37.4)),  # 1
    (48.352, 7.05, (1.84667, 23.8)),
    (95.755, 1.29, None),
    (93.722, 5.94, (1.75815, 51.7)),
    (-96.642, 0.11, None),  # 5
    (2265.562, 4.85, (1.49689, 81.6)),
    (-49.411, 0.08, None),
    (119.258, 1.9, (1.56124, 46.7)),
    (40.472, 2.17, None),
    (100.441, 1.92, (1.87539, 26.5)),  # 10
    (43.591, 5.96, (1.62831, 64)),
    (-140.854, 0.2, None),
    (44.123, 4.85, (1.81643, 46.6)),
    (-5194.885, 2.93, None),
    (INF, 2.87, None),  # 15: stop
    (565.913, 1.85, (1.66816, 59.8)),
    (32.802, 4.08, None),
    (-93.004, 1.96, (1.69895, 30.1)),
    (42.701, 7.0, (1.92322, 18.9)),
    (-128.791, 16.88, None),  # 20
    (-81.578, 4.45, (1.85264, 23.4)),
    (73.624, 1.93, None),
    (75.367, 5.31, (1.58313, 59.4)),
    (-65.208, 5.31, None),
    (70.409, 8.58, (1.58313, 59.4)),  # 25
    (-45.942, 1.97, None),
    (-43.449, 1.91, (1.58313, 59.4)),
    (234.483, 26.95, None),
    (126.223, 4.06, (1.58682, 40.8)),
    (-133.29, 0.12, None),  # 30
    (67.398, 6.53, (1.49674, 81.6)),
    (-59.104, 1.62, (1.77332, 26.5)),
    (-297.679, 2.95, None),
    (-93.896, 3.89, (1.84664, 23.8)),
    (-42.064, 1.95, (1.79584, 48.3)),  # 35
    (69.704, 28.19, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.11099e-06, -7.29024e-09, 4.55355e-11, -4.80346e-14),
    24: (0.0, -4.92123e-06, -3.26667e-09, 4.29777e-11, -4.54461e-14),
    25: (0.0, 9.62743e-07, 2.46457e-09, -1.40208e-11, 3.68058e-14),
    26: (0.0, 8.94948e-07, 2.56214e-09, -1.02963e-11, 2.94297e-14),
    27: (0.0, -1.09391e-07, 1.89244e-08, -2.42908e-11, -3.62793e-14),
    28: (0.0, 5.11595e-06, 1.68284e-08, -3.73237e-11, 1.67514e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-5")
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
