"""US12386162B2/example-2: camera lens, 14 elements, 51.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.6 / 1.85
HALF_FIELD = 22.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-39.70605, 1.8, (1.738, 32.3)),  # 1
    (68.44172, 3.469, (1.92286, 20.9)),
    (740.5507, 0.985, None),
    (-250.61896, 4.504, (1.59319, 67.9)),
    (-42.16654, 0.2, None),  # 5
    (41.73745, 0.103, (1.56093, 36.6)),
    (40.99975, 5.408, (1.83481, 42.7)),
    (-316.20679, 0.2, None),
    (36.83151, 7.628, (1.49782, 82.6)),
    (-47.01014, 1.5, (1.62004, 36.4)),  # 10
    (25.3813, 4.386, None),
    (INF, 10.848, None),  # 12: stop
    (INF, 3.0, None),
    (-22.68035, 1.1, (1.64769, 33.7)),
    (219.0988, 0.2, None),  # 15
    (85.95366, 4.848, (1.83481, 42.7)),
    (-48.7007, 0.1, (1.56093, 36.6)),
    (-38.65718, 2.196, None),
    (-133.55548, 6.3, (1.603, 65.4)),
    (-26.81373, 2.5, None),  # 20
    (-112.24414, 2.782, (1.90265, 35.7)),
    (-53.62057, 5.134, None),
    (-41.69274, 2.0, (1.53172, 48.8)),
    (-133.37205, 2.166, None),
    (-49.50596, 2.0, (1.60342, 38)),  # 25
    (INF, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.44128e-07, 9.38473e-10, -2.90073e-12, 6.84753e-15),
    18: (0.0, 1.66834e-05, 1.07396e-08, 3.36895e-11, -1.25245e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-2")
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
# From surface 26.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[25:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
