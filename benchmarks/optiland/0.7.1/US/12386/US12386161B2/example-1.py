"""US12386161B2/example-1: camera lens, 14 elements, 84 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84 / 1.44
HALF_FIELD = 14.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (77.785, 4.68, (1.76385, 48.5)),  # 1
    (172.845, 0.2, None),
    (63.371, 5.95, (1.497, 81.5)),
    (170.333, 0.2, None),
    (54.7, 13.38, (1.497, 81.5)),  # 5
    (-89.309, 1.6, (1.834, 37.2)),
    (115.572, 4.26, None),
    (686.201, 3.52, (1.94594, 18)),
    (-143.362, 0.2, None),
    (457.173, 1.4, (1.673, 38.3)),  # 10
    (36.221, 13.31, None),
    (INF, 4.29, None),  # 12: stop
    (-68.576, 1.4, (1.72825, 28.5)),
    (34.701, 9.22, (1.8707, 40.7)),
    (-101.27, 5.79, None),  # 15
    (40.392, 4.86, (1.72916, 54.7)),
    (192.612, 1.4, (1.6727, 32.1)),
    (76.112, 2.5, None),
    (206.498, 5.26, (1.85135, 40.1)),
    (-91.873, 1.0, None),  # 20
    (75.769, 4.06, (1.92286, 20.9)),
    (-274.316, 1.2, (1.77047, 29.7)),
    (29.541, 8.48, None),
    (-73.133, 3.03, (1.58313, 59.4)),
    (-253.666, 16.31, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -9.07618e-06, -6.11165e-09, -1.04661e-11),
    20: (0.0, -5.22186e-06, -4.28155e-09, -8.68689e-12),
    24: (0.0, -2.2598e-05, 2.4383e-08, -3.1325e-11),
    25: (0.0, -2.22797e-05, 2.16423e-08, -1.32136e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386161B2/example-1")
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
