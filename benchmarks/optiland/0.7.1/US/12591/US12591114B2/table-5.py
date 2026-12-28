"""US12591114B2/table-5: camera lens, 7 elements, 15.87 mm, f/1.679. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 15.87 / 1.679
HALF_FIELD = 15.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-16.1545, 1.5, (1.64, 34.47)),  # 1
    (29.3143, 1.325, None),
    (22.4413, 3.5, (1.69, 31.08)),
    (-70.5212, 0.9161, None),
    (INF, 0.1, None),  # 5: stop
    (17.665, 4.3217, (1.44, 95.1)),
    (-17.665, 1.7245, None),
    (8.9136, 4.0, (1.58, 59.46)),
    (194.9548, 0.8, (1.69, 31.16)),
    (7.0895, 2.146, None),  # 10
    (8.6147, 3.8638, (1.68, 55.56)),
    (14.0321, 1.9701, None),
    (-76.4746, 1.733, (1.69, 31.08)),
    (32.1216, 2.9441, None),
    (INF, 1.05, (1.52, 64.21)),  # 15
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.8271e-05, 5.9776e-07, -3.4406e-08, 8.7411e-10, -5.812e-12, -4.3626e-14, 0.0),
    4: (0.0, 4.1503e-05, 2.7181e-07, 1.4009e-08, -1.1311e-09, 3.6539e-11, -3.9143e-13, 0.0),
    13: (99.0, -2.0074e-03, -2.9249e-05, 6.1365e-06, -8.2939e-07, 6.4084e-08, -2.5213e-09, 3.9531e-11),
    14: (-62.8703, -1.2996e-03, -5.061e-05, 9.4551e-06, -9.5569e-07, 5.7514e-08, -1.8419e-09, 2.4052e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591114B2/table-5")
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
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
