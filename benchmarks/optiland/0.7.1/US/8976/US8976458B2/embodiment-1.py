"""US8976458B2/embodiment-1: telephoto lens, 15 elements, 146.214 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 146.214 / 2.91
HALF_FIELD = 4.1995

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.5645, 4.6924, (1.92286, 20.9)),  # 1
    (135.4931, 0.2, None),
    (62.5162, 5.7968, (1.437, 95.1)),
    (320.4042, 0.2, None),
    (46.679, 7.0475, (1.59349, 67)),  # 5
    (3705.0386, 1.6, (1.90366, 31.3)),
    (62.156, 10.1213, None),
    (37.4456, 1.3, (2.00069, 25.5)),
    (21.729, 6.303, (1.437, 95.1)),
    (97.5998, 2.427, None),  # 10
    (122.0685, 1.05, (1.62041, 60.3)),
    (38.5429, 14.2504, None),
    (INF, 2.0, None),  # 13: stop
    (60.3918, 3.5923, (1.7725, 49.6)),
    (-27.3494, 1.0, (1.74077, 27.8)),  # 15
    (20.3952, 2.6624, None),
    (34.4719, 2.5155, (1.883, 40.8)),
    (-132.9454, 3.0397, None),
    (-44.9332, 1.2, (1.92286, 20.9)),
    (12.1735, 8.1233, (1.84666, 23.8)),  # 20
    (-15.4531, 0.8, (1.8042, 46.5)),
    (46.8866, 7.9192, None),
    (-254.9642, 2.1187, (1.92286, 20.9)),
    (-35.7963, 5.6736, None),
    (-21.0709, 1.5992, (1.48749, 70.4)),  # 25
    (-17.3788, 35.3477, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976458B2/embodiment-1")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
