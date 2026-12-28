"""US10429609B2/embodiment-3: telephoto lens, 17 elements, 392.56 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 392.56 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (178.783, 15.2, (1.5927, 35.3)),  # 1
    (1415.744, 124.89, None),
    (108.327, 15.15, (1.43387, 95.1)),
    (-192.136, 0.15, None),
    (-197.207, 3.0, (1.85478, 24.8)),  # 5
    (76.176, 0.15, None),
    (73.738, 12.64, (1.43387, 95.1)),
    (13386.147, 11.63, None),
    (86.704, 5.89, (1.89286, 20.4)),
    (159.733, 33.1, None),  # 10
    (69.154, 2.3, (1.65412, 39.7)),
    (45.945, 1.53, None),
    (55.402, 8.24, (1.66672, 48.3)),
    (2426.623, 3.0, None),
    (INF, 2.0, None),  # 15: stop
    (174.74, 2.0, (1.90366, 31.3)),
    (37.347, 4.13, (1.497, 81.5)),
    (52.89, 15.51, None),
    (87.342, 4.14, (1.84666, 23.8)),
    (403.419, 1.07, None),  # 20
    (95.943, 4.24, (1.85478, 24.8)),
    (-94.709, 1.5, (1.76385, 48.5)),
    (38.328, 6.23, None),
    (-80.394, 1.5, (1.76385, 48.5)),
    (109.369, 3.26, None),  # 25
    (72.385, 12.53, (1.673, 38.1)),
    (-32.147, 1.7, (1.59522, 67.7)),
    (-300.12, 0.15, None),
    (144.097, 9.42, (1.85478, 24.8)),
    (-34.206, 2.0, (1.89286, 20.4)),  # 30
    (1892.91, 0.16, None),
    (INF, 2.2, (1.51633, 64.1)),
    (INF, 61.34, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429609B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
