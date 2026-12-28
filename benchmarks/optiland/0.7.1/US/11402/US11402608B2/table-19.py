"""US11402608B2/table-19: camera lens, 12 elements, 83.42 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.42 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2771.91, 3.0, (1.6134, 44.3)),  # 1
    (77.55, 1.06, None),
    (71.072, 11.59, (1.43875, 95)),
    (233.833, 1.7, None),
    (169.341, 5.96, (1.83481, 42.7)),  # 5
    (504.067, 1.56, None),
    (75.757, 7.72, (1.43875, 95)),
    (208.698, 21.29, None),
    (45.357, 7.07, (1.883, 40.8)),
    (91.22, 1.57, None),  # 10
    (36.235, 9.13, (1.43875, 95)),
    (182.643, 0.8, None),
    (189.667, 2.5, (1.673, 38.3)),
    (22.507, 8.89, None),
    (INF, 4.9, None),  # 15: stop
    (-40.735, 1.3, (1.673, 38.3)),
    (27.931, 11.61, (1.90043, 37.4)),
    (-67.789, 1.3, None),
    (-47.419, 1.3, (1.738, 32.3)),
    (32.679, 8.18, (1.83481, 42.7)),  # 20
    (-66.97, 0.25, None),
    (190.114, 3.25, (1.7725, 49.5)),
    (-202.19, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.503858, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -2.51e-06, -1.181e-08, 1.073e-12, -2.199e-14, -2.692e-17),
    23: (0.0, 2.395e-07, -1.141e-08, 9.221e-12, -3.61e-14, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-19")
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
