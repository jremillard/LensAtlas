"""US8537249B2/embodiment-13: camera lens, 14 elements, 41.2 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 41.2 / 4.12
HALF_FIELD = 15.1884

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.3991, 4.5704, (1.48749, 70.4)),  # 1
    (-343.0262, 0.15, None),
    (45.9094, 1.0, (1.85026, 32.3)),
    (31.9579, 5.0, (1.497, 81.6)),
    (90.3099, 1.3146, None),  # 5
    (-323.9893, 0.8, (1.8061, 33.3)),
    (13.502, 2.1606, (1.94595, 18)),
    (29.033, 1.3057, None),
    (-34.7538, 0.7, (1.8042, 46.5)),
    (154.0604, 17.2763, None),  # 10
    (17.4448, 3.8192, (1.73077, 40.5)),
    (1224.2257, 1.5039, None),
    (INF, 1.5, None),  # 13: stop
    (30.587, 0.8, (1.90366, 31.3)),
    (11.475, 3.1328, (1.48749, 70.4)),  # 15
    (28.2596, 1.6, None),
    (19.2714, 5.0, (1.58913, 61.3)),
    (-17.2633, 0.7, (1.76182, 26.6)),
    (-28.1361, 2.6, None),
    (41.7576, 0.7, (1.7725, 49.6)),  # 20
    (16.8356, 20.4361, None),
    (-21.3638, 0.8, (1.8042, 46.5)),
    (288.2, 1.4965, None),
    (49.6096, 3.5826, (1.84666, 23.8)),
    (-58.1867, 15.049894, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.48157e-05, -1.02135e-07, -5.32997e-10, -3.87104e-11),
    12: (0.0, -7.26971e-06, 5.27317e-08, -4.12658e-09, -1.24227e-11),
    17: (0.0, -3.67976e-05, 1.80968e-07, -4.33876e-09, 3.84812e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8537249B2/embodiment-13")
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
