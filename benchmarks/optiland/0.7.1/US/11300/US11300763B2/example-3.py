"""US11300763B2/example-3: telephoto lens, 17 elements, 390.15 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 390.15 / 2.91
HALF_FIELD = 3.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (204.916, 17.53, (1.497, 81.5)),  # 1
    (-560.323, 155.11, None),
    (55.653, 11.71, (1.43387, 95.1)),
    (-906.488, 0.3, None),
    (603.672, 1.8, (1.85478, 24.8)),  # 5
    (39.895, 0.61, None),
    (40.089, 10.35, (1.43387, 95.1)),
    (274.117, 7.48, None),
    (46.77, 7.05, (1.89286, 20.4)),
    (305.115, 0.2, None),  # 10
    (171.992, 1.5, (1.804, 46.5)),
    (30.98, 8.16, (1.43875, 94.7)),
    (225.443, 1.74, None),
    (INF, 1.0, None),  # 14: stop
    (966.501, 1.3, (1.7432, 49.3)),  # 15
    (45.459, 20.37, None),
    (328.466, 2.73, (1.51742, 52.4)),
    (-94.698, 2.0, None),
    (129.182, 4.24, (1.8061, 33.3)),
    (-54.881, 1.4, (1.53775, 74.7)),  # 20
    (42.446, 4.86, None),
    (-58.304, 1.4, (1.76385, 48.5)),
    (59.365, 2.69, None),
    (61.179, 7.92, (1.66565, 35.6)),
    (-39.245, 1.7, (1.43875, 94.7)),  # 25
    (83.633, 3.65, None),
    (72.159, 8.81, (1.66565, 35.6)),
    (-40.604, 1.8, (1.94595, 18)),
    (-506.009, 15.98, None),
    (83.596, 3.31, (1.85478, 24.8)),  # 30
    (263.097, 38.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.26814e-08, -5.40105e-13, 3.39277e-18, -9.9534e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300763B2/example-3")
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
