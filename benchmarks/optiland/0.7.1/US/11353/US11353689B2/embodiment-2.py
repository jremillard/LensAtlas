"""US11353689B2/embodiment-2: camera lens, 15 elements, 80.04 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 80.04 / 1.95
HALF_FIELD = 19.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (1000.0, 3.5, (1.738, 32.33)),  # 1
    (40.384, 12.0, (1.9165, 31.6)),
    (409.202, 0.3, None),
    (56.277, 6.189, (1.90525, 35.04)),
    (139.699, 0.3, None),  # 5
    (34.463, 7.958, (1.53775, 74.7)),
    (-1013.557, 4.0, (1.85025, 32.27)),
    (28.0, 4.002, None),
    (149.479, 5.783, (1.53775, 74.7)),
    (-42.25, 3.0, (1.6393, 44.87)),  # 10
    (-1000.0, 4.806, None),
    (INF, 6.668, None),  # 12: stop
    (-45.455, 1.3, (1.51742, 52.43)),
    (165.54, 6.244, (1.72915, 54.68)),
    (-70.579, 0.719, None),  # 15
    (-127.007, 1.5, (1.5927, 35.31)),
    (125.479, 8.5, (1.90525, 35.04)),
    (-111.16, 0.3, None),
    (656.158, 3.53, (1.497, 81.54)),
    (-164.512, 1.192, None),  # 20
    (175.029, 13.0, (1.90525, 35.04)),
    (-33.684, 2.728, (1.6727, 32.1)),
    (143.905, 6.974, None),
    (-35.325, 2.5, (1.69895, 30.13)),
    (-67.5258, 18.7, None),  # 25
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 0.5, None),
    (INF, 0.06713, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11353689B2/embodiment-2")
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
